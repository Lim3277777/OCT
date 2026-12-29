"""Explicit, local bookkeeping for introductory two-electron steps."""

from __future__ import annotations

import re
from collections import Counter
from dataclasses import dataclass
from itertools import count

from rdkit import Chem, rdBase
from rdkit.Chem import rdMolDescriptors

Site = tuple[int, ...]
Move = tuple[Site, Site]


def parse(smiles: str, *, mapped: bool = False) -> Chem.Mol:
    if not isinstance(smiles, str) or not smiles or re.search(r"\s|\||>>|\*", smiles):
        raise ValueError("Use one SMILES without names or annotations. Separate species with dots.")
    options = Chem.SmilesParserParams()
    options.removeHs = False
    options.parseName = options.allowCXSMILES = False
    with rdBase.BlockLogs():
        mol = Chem.MolFromSmiles(smiles, options)
    if mol is None or not mol.GetNumAtoms():
        raise ValueError("Cannot read this structure. Check valence and brackets.")
    ids = [a.GetAtomMapNum() for a in mol.GetAtoms()]
    if mapped and 0 in ids:
        raise ValueError("The tutor must label every explicit atom on both sides of a step.")
    if len(set(ids) - {0}) != sum(i != 0 for i in ids):
        raise ValueError("Atom labels must be unique on each side.")
    if any(a.GetNumRadicalElectrons() or a.GetAtomicNum() == 0 for a in mol.GetAtoms()):
        raise ValueError("Use closed-shell species. A single electron needs a fishhook.")
    if any(
        b.GetBondType()
        not in (
            Chem.BondType.SINGLE,
            Chem.BondType.DOUBLE,
            Chem.BondType.TRIPLE,
            Chem.BondType.AROMATIC,
        )
        for b in mol.GetBonds()
    ):
        raise ValueError("This lesson only supports ordinary covalent bonds.")
    if any(
        a.GetChiralTag()
        not in (
            Chem.ChiralType.CHI_UNSPECIFIED,
            Chem.ChiralType.CHI_TETRAHEDRAL_CCW,
            Chem.ChiralType.CHI_TETRAHEDRAL_CW,
        )
        for a in mol.GetAtoms()
    ):
        raise ValueError(
            "Only tetrahedral centers and ordinary alkene stereochemistry can be drawn."
        )
    return mol


def identity(mol: Chem.Mol) -> str:
    copy = Chem.Mol(mol)
    for atom in copy.GetAtoms():
        atom.SetAtomMapNum(0)
    with rdBase.BlockLogs():
        Chem.AssignStereochemistry(copy, cleanIt=True, force=True)
        return Chem.MolToSmiles(Chem.RemoveHs(copy), isomericSmiles=True)


def inspect_structure(smiles: str) -> dict[str, object]:
    """Return formula, charge, connectivity and working labels. Newly assigned labels are arbitrary."""
    mol = parse(smiles)
    taken = {a.GetAtomMapNum() for a in mol.GetAtoms()}
    free = (i for i in count(1) if i not in taken)
    assigned = []
    for a in mol.GetAtoms():
        if not a.GetAtomMapNum():
            a.SetAtomMapNum(next(free))
            assigned.append(a.GetAtomMapNum())
    return {
        "formula": rdMolDescriptors.CalcMolFormula(mol),
        "charge": Chem.GetFormalCharge(mol),
        "smiles": identity(mol),
        "labeled_smiles": Chem.MolToSmiles(mol, canonical=False),
        "new_local_labels": assigned,
        "atoms": [
            {
                "id": a.GetAtomMapNum(),
                "element": a.GetSymbol(),
                "isotope": a.GetIsotope(),
                "charge": a.GetFormalCharge(),
                "attached_H": a.GetTotalNumHs(includeNeighbors=True),
                "neighbors": {
                    str(b.GetOtherAtom(a).GetAtomMapNum()): b.GetBondTypeAsDouble()
                    for b in a.GetBonds()
                },
            }
            for a in mol.GetAtoms()
        ],
    }


def _parse_move(raw: str, ids: set[int]) -> Move:
    if not isinstance(raw, str) or not re.fullmatch(
        r"[1-9]\d{0,8}(-[1-9]\d{0,8})?>[1-9]\d{0,8}(-[1-9]\d{0,8})?", raw
    ):
        raise ValueError("Write one pair as 1>1-2, 1-2>2, or 1-2>2-3.")
    src, dst = (tuple(sorted(map(int, t.split("-")))) for t in raw.split(">"))
    if not set(src + dst) <= ids:
        raise ValueError("The arrow refers to an atom missing from the starting structure.")
    if (
        any(len(set(x)) != len(x) for x in (src, dst))
        or src == dst
        or len(set(src) & set(dst)) != 1
    ):
        raise ValueError(
            "A pair must change location. Use a shared endpoint for a local bond change."
        )
    return src, dst


def _edges(mol: Chem.Mol) -> Counter:
    return Counter(
        {
            tuple(
                sorted((b.GetBeginAtom().GetAtomMapNum(), b.GetEndAtom().GetAtomMapNum()))
            ): b.GetBondTypeAsDouble()
            for b in mol.GetBonds()
        }
    )


@dataclass
class Step:
    before: Chem.Mol
    after: Chem.Mol
    arrows: list[Move]
    changes: list[dict]


def verify(before: str, after: str, moves: list[str]) -> Step:
    if not isinstance(moves, list) or not moves:
        raise ValueError("Specify the moving electron pairs for one elementary event.")
    reactants, products = parse(before, mapped=True), parse(after, mapped=True)
    start, end = ({a.GetAtomMapNum(): a for a in m.GetAtoms()} for m in (reactants, products))
    if start.keys() != end.keys():
        raise ValueError(
            "An atom was added or lost. Include the leaving group and any transferring hydrogen."
        )
    for i, a in start.items():
        b = end[i]
        if (a.GetAtomicNum(), a.GetIsotope()) != (b.GetAtomicNum(), b.GetIsotope()):
            raise ValueError(f"Atom {i} changes element or isotope.")
        if a.GetTotalNumHs() != b.GetTotalNumHs():
            raise ValueError(
                f"Hidden H count changes at {i}. Make the moving hydrogen a separate [H:n] on both sides."
            )
        if a.GetAtomicNum() not in (1, 5, 6, 7, 8, 9, 14, 15, 16, 17, 35, 53) and (
            a.GetDegree() or b.GetDegree()
        ):
            raise ValueError(f"Bonded element {a.GetSymbol()} is outside this electron-pair model.")
    if Chem.GetFormalCharge(reactants) != Chem.GetFormalCharge(products):
        raise ValueError("Net charge changes. Check omitted ions and formal charges.")
    old, new = _edges(reactants), _edges(products)
    flow, drawn, arrows = Counter(), Counter(), []
    outer = Chem.GetPeriodicTable().GetNOuterElecs
    for index, raw in enumerate(moves, 1):
        try:
            src, dst = _parse_move(raw, set(start))
            drawn[src] += 1
            if len(src) == 1:
                a = start[src[0]]
                available = outer(a.GetAtomicNum()) - a.GetFormalCharge() - a.GetTotalValence()
                if (
                    a.GetAtomicNum() not in (5, 6, 7, 8, 9, 14, 15, 16, 17, 35, 53)
                    or available < 2 * drawn[src]
                ):
                    raise ValueError(
                        f"Atom {src[0]} lacks an available lone pair. Locate the occupied orbital first."
                    )
            elif drawn[src] > old[src]:
                raise ValueError(f"Bond {src} cannot supply this pair. Check the arrow tail.")
            if old[src] == 1.5 or old[dst] == 1.5:
                raise ValueError(
                    "Changing an aromatic bond requires a separate resonance analysis."
                )
            flow[src] -= 1
            flow[dst] += 1
            arrows.append((src, dst))
        except ValueError as error:
            raise ValueError(f"Arrow {index}. {error}") from None
    if set(drawn) & {d for _, d in arrows}:
        raise ValueError(
            "A pair is sent back through an occupied source. Remove cancelling moves or split successive events."
        )
    changes = []
    for bond in sorted(set(old) | set(new) | {s for s in flow if len(s) == 2}):
        i, j = bond
        if old[bond] + flow[bond] != new[bond]:
            raise ValueError(
                f"Bond {i}–{j} would have order {old[bond] + flow[bond]:g}. The product shows {new[bond]:g}. Check the partner arrow."
            )
        if flow[bond]:
            changes.append({"atoms": [i, j], "before": int(old[bond]), "after": int(new[bond])})
    for i, a in start.items():
        # A lone pair contributes two owned electrons. A bond contributes one per atom.
        q = (
            a.GetFormalCharge()
            - 2 * flow[i,]
            - sum(v for s, v in flow.items() if len(s) == 2 and i in s)
        )
        if q != end[i].GetFormalCharge():
            raise ValueError(
                f"Atom {i} would have formal charge {q:+}. Check which end keeps the pair."
            )
    return Step(reactants, products, arrows, changes)


def check_step(before: str, after: str, moves: list[str]) -> dict[str, object]:
    """Check a mapped closed-shell proposal. Moves like 1>1-2 and 2-3>3 describe simultaneous electron pairs."""
    try:
        step = verify(before, after, moves)
    except ValueError as exc:
        return {"balanced": False, "feedback": str(exc)}
    return {
        "balanced": True,
        "bonds": step.changes,
        "charge": Chem.GetFormalCharge(step.before),
        "scope": "Atom, hydrogen, charge and pair bookkeeping only. Check stereochemistry, conditions and plausibility separately.",
    }
