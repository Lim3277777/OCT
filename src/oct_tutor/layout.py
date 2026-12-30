"""Two-dimensional classroom sketches. Coordinates are points, y increasing downwards."""

from __future__ import annotations

import cmath
import math
from dataclasses import dataclass

from rdkit import Chem
from rdkit.Chem import rdDepictor

from .chemistry import Move


@dataclass(frozen=True)
class Curve:
    start: complex
    c1: complex
    c2: complex
    tip: complex
    dots: tuple[complex, ...]

    def at(self, t):
        u = 1 - t
        return (
            u**3 * self.start + 3 * u * u * t * self.c1 + 3 * u * t * t * self.c2 + t**3 * self.tip
        )


@dataclass
class Drawing:
    mol: Chem.Mol
    xy: list[complex]
    curves: list[Curve]
    plus: list[complex]


def unit(z):
    return z / abs(z) if abs(z) > 0.0001 else 1 + 0j


def _fold_diene(mol, ids, moves):
    """Show the s-cis arrangement in an acyclic [4+2] teaching diagram."""
    if len(moves) != 3 or len(Chem.GetMolFrags(mol)) != 2:
        return None
    if any(len(src) != 2 or len(dst) != 2 for src, dst in moves):
        return None
    partners = {}
    forming = {}
    middle = []
    for src, dst in moves:
        i, j = (ids[k] for k in src)
        bond = mol.GetBondBetweenAtoms(i, j)
        if (
            not bond
            or bond.GetBondTypeAsDouble() != 2
            or bond.IsInRing()
            or bond.GetStereo() != Chem.BondStereo.STEREONONE
        ):
            return None
        partners.update({i: j, j: i})
        a, b = (ids[k] for k in dst)
        if edge := mol.GetBondBetweenAtoms(a, b):
            if edge.IsInRing() or edge.GetBondTypeAsDouble() != 1:
                return None
            middle.append((a, b))
        else:
            forming.update({a: b, b: a})
    if len(middle) != 1 or len(partners) != 6 or len(forming) != 4:
        return None
    b, c = middle[0]
    if b not in partners or c not in partners:
        return None
    a, d = partners[b], partners[c]
    if a not in forming or d not in forming or partners.get(forming[a]) != forming[d]:
        return None
    # Pin only the six participating atoms. Let RDKit place substituents.
    from rdkit.Geometry import Point2D

    order = (a, b, c, d, forming[d], forming[a])
    diene = next(group for group in Chem.GetMolFrags(mol) if b in group)
    if len(set(order)) != 6 or forming[d] in diene:
        return None
    guide = [
        (0, 1),
        (-math.sqrt(0.75), 0.5),
        (-math.sqrt(0.75), -0.5),
        (0, -1),
        (2.8, -0.5),
        (2.8, 0.5),
    ]
    template = {i: Point2D(1.5 * x, 1.5 * y) for i, (x, y) in zip(order, guide)}
    rdDepictor.Compute2DCoords(mol, coordMap=template, canonOrient=False, bondLength=1.5)
    points = [complex(x, -y) * 20 for x, y, _ in mol.GetConformer().GetPositions()]
    # Avoid the unattached-fragment spacing RDKit may apply after fitting.
    for group in Chem.GetMolFrags(mol):
        fixed = [i for i in group if i in template]
        if not fixed:
            return None
        j = fixed[0]
        shift = complex(template[j].x, -template[j].y) * 20 - points[j]
        for i in group:
            points[i] += shift
    if any(abs(p - 42) < 19 for p in points) or any(
        abs(points[i] - points[j]) < 20 for i in diene for j in range(len(points)) if j not in diene
    ):
        return None
    origin = complex(50 - min(p.real for p in points), 88 - min(p.imag for p in points))
    return [z + origin for z in points], [origin + 42]


def _arrange(mol, ids, moves, *, alternative=False, turn=0):
    # Turn the two partners to face one another without reflecting a stereocenter.
    if alternative:
        from rdkit.Chem import rdCoordGen

        rdCoordGen.AddCoords(mol)
        scale = 30
    else:
        rdDepictor.Compute2DCoords(mol, bondLength=1.5)
        scale = 20
        # A drawn alpha H opposite the next carbon leaves no clear arc to the pi bond.
        for src, dst in moves:
            if len(src) != 2 or len(dst) != 2 or len(set(src) & set(dst)) != 1:
                continue
            h, c, other = (
                ids[next(iter(group))]
                for group in (set(src) - set(dst), set(src) & set(dst), set(dst) - set(src))
            )
            if (
                mol.GetAtomWithIdx(h).GetAtomicNum() == 1
                and mol.GetAtomWithIdx(c).GetAtomicNum() == 6
                and mol.GetAtomWithIdx(c).GetDegree() == 4
                and mol.GetBondBetweenAtoms(c, other) is not None
            ):
                from rdkit.Geometry import Point2D

                guide = {c: Point2D(0, 0), h: Point2D(1.5, 0), other: Point2D(0, 1.5)}
                rdDepictor.Compute2DCoords(mol, bondLength=1.5, coordMap=guide)
                break
    conf = mol.GetConformer()
    raw = [complex(p[0], -p[1]) * scale for p in conf.GetPositions()]
    groups = list(Chem.GetMolFrags(mol))
    anchor = {}
    for src, dest in moves:
        if len(dest) != 2:
            continue
        a, b = map(ids.get, dest)
        if not any(a in g and b in g for g in groups):
            anchor = {a, b}
            break
    # Keep spectator ions out of the gap that a transfer has to cross.
    if anchor:
        groups.sort(key=lambda group: anchor.isdisjoint(group))
    points = [0j] * len(raw)
    cursor = 50
    plus = []
    for k, g in enumerate(groups):
        center = sum(raw[i] for i in g) / len(g)
        focus = next((i for i in g if i in anchor), None)
        rotate = 1
        base = center
        if focus is not None:
            base = raw[focus]
            if abs(base - center) > 1:
                rotate = (1 if k == 0 else -1) / unit(base - center)
        if len(g) > 1:
            # Snap the first bond to a 30 degree increment without reflecting the graph.
            a = g[0]
            b = mol.GetAtomWithIdx(a).GetNeighbors()[0].GetIdx()
            angle = cmath.phase((raw[b] - raw[a]) * rotate)
            grid = math.pi / 6
            if not mol.GetBondBetweenAtoms(a, b).IsInRingSize(5):
                rotate *= cmath.exp(1j * (round(angle / grid) * grid - angle))
        if k == 1 and turn:
            rotate *= cmath.exp(1j * math.radians(turn))
        local = {i: (raw[i] - base) * rotate for i in g}
        x0 = min(p.real for p in local.values())
        if k:
            plus.append(complex(cursor - 28, 92))
        for i, p in local.items():
            points[i] = p + complex(cursor - x0, 92)
        cursor = max(points[i].real for i in g) + 56
    if len(groups) == 2 and len(groups[0]) == 1 and anchor:
        a = groups[0][0]
        b = next(i for i in anchor if i != a)
        if abs(points[b] - points[a]) > 110:
            near = points[b] - 44 - 59j
            if all(abs(points[i] - near) > 32 for i in groups[1]):
                points[a] = near
                plus.clear()
    # Leave a full bond length above the highest label and curve.
    shift = 1j * max(0, 88 - min(z.imag for z in points))
    return [p + shift for p in points], [p + shift for p in plus]


def _distance(z, a, b):
    d = b - a
    return abs(z - (a + d * max(0, min(1, ((z - a) / d).real)))) if d else abs(z - a)


def _arc(src, dst, pos, radius, side, reach, existing, inset, approach):
    # A new bond is drawn toward the receiving atom. A pi shift aims at the existing bond.
    a = sum(pos[i] for i in src) / len(src)
    target = next(iter(set(dst) - set(src)), dst[0])
    b = sum(pos[i] for i in dst) / 2 if existing else pos[target]
    direct = unit(b - a)
    normal = direct * side * 1j
    start_dir = unit(direct * (0.24 if len(src) == 1 else 0.12) + normal)
    end_dir = unit(-direct * approach + normal)
    dots = ()
    if len(src) == 1:
        if start_dir.real > 0.7 and start_dir.imag < 0:
            # The upper-right corner is occupied by a possible superscript.
            start_dir = unit(0.18 - 1j)
        mid = a + start_dir * min(radius[src[0]], 6.8)
        dots = (mid - 1.65j * start_dir, mid + 1.65j * start_dir)
        start = mid + 2.6 * start_dir
    else:
        start = a + inset * start_dir
    gap = 3.5 if existing else radius[target] - 1
    tip = b + end_dir * gap
    height = reach * min(34, max(13, abs(b - a) * 0.31))
    return Curve(start, start + start_dir * height, tip + end_dir * height, tip, dots)


class _Crowded(ValueError):
    """The current spacing does not leave a clear arrow path."""


def _curves(mol, points, ids, moves, plus, *, cyclic=False):
    pos = {k: points[v] for k, v in ids.items()}
    small = {i for g in Chem.GetMolFrags(mol) if len(g) <= 2 for i in g}
    radius = {
        k: 9
        if mol.GetAtomWithIdx(v).GetAtomicNum() != 6
        or v in small
        or mol.GetAtomWithIdx(v).GetFormalCharge()
        else 5.8
        for k, v in ids.items()
    }
    bonds = [(points[b.GetBeginAtomIdx()], points[b.GetEndAtomIdx()]) for b in mol.GetBonds()]
    paths = []
    curves = []
    for src, dst in moves:
        existing = len(dst) == 2 and (
            cyclic or mol.GetBondBetweenAtoms(ids[dst[0]], ids[dst[1]]) is not None
        )
        options = []
        inset = (
            4.45
            if len(src) == 2
            and mol.GetBondBetweenAtoms(ids[src[0]], ids[src[1]]).GetBondTypeAsDouble() > 1
            else 3.1
        )
        for side, approach in ((-1, 0.38), (1, 0.38), (-1, 1.15), (1, 1.15)):
            for reach in (1, 1.4, 1.85, 0.72, 0.45):
                c = _arc(src, dst, pos, radius, side, reach, existing, inset, approach)
                samples = [c.at(i / 50) for i in range(51)]
                # Keep the curve off labels, the skeleton and earlier arrows.
                gap = min(
                    [abs(z - p) - radius[k] + 1.8 for z in samples for k, p in pos.items()]
                    + [_distance(z, a, b) - 2.25 for a, b in bonds for z in samples]
                    + [abs(z - p) - 5.6 for z in samples for p in paths + plus]
                    + [_distance(z, a, b) - 2 for a, b in bonds for z in c.dots]
                )
                score = (
                    max(0, -gap) * 100
                    + (reach if reach >= 1 else 2 - reach)
                    + approach * 0.28
                    + (0 if (c.c1 + c.c2).imag < (c.tip + c.start).imag else 0.15)
                )
                options.append((score, c, samples))
        score, c, samples = min(options, key=lambda option: option[0])
        if score > 78:
            raise _Crowded(
                "The arrows are too crowded for a reliable sketch. Show the structures separately."
            )
        paths.extend(samples + list(c.dots))
        curves.append(c)
    return curves


def layout(source: Chem.Mol, moves: list[Move] | None = None) -> Drawing:
    mol = Chem.Mol(source)
    acidic = [
        a.GetIdx()
        for a in mol.GetAtoms()
        if a.GetAtomicNum() == 8
        and a.GetFormalCharge() == 1
        and a.GetDegree() == 2
        and a.GetTotalNumHs() == 1
    ]
    if acidic:
        mol = Chem.AddHs(mol, onlyOnAtoms=acidic)
    ids = {a.GetAtomMapNum() or -(a.GetIdx() + 1): a.GetIdx() for a in mol.GetAtoms()}
    for a in mol.GetAtoms():
        a.SetAtomMapNum(0)
    Chem.Kekulize(mol, clearAromaticFlags=True)
    guide = _fold_diene(mol, ids, moves or [])
    # Let RDKit try its other 2D depiction engine before rejecting a crowded step.
    for alternative, turn in ((False, 0), (False, 60), (True, 0), (True, 60), (True, -60)):
        xy, marks = guide or _arrange(mol, ids, moves or [], alternative=alternative, turn=turn)
        try:
            curves = _curves(mol, xy, ids, moves or [], marks, cyclic=guide is not None)
        except _Crowded:
            if guide or turn == -60:
                raise
            continue
        break
    conf = mol.GetConformer()
    for i, z in enumerate(xy):
        conf.SetAtomPosition(i, (z.real / 20, -z.imag / 20, 0))
    Chem.WedgeMolBonds(mol, conf)
    return Drawing(mol, xy, curves, marks)
