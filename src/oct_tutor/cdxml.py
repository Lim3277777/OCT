"""Monochrome CDXML writer for organic chemistry diagrams."""

from __future__ import annotations

from itertools import count

from lxml import etree
from rdkit import Chem

BOND_LENGTH_PT = 30.0
BBOX_PAD = 12.0

COLOR_TABLE = ((1.0, 1.0, 1.0), (0.0, 0.0, 0.0))

ACS_LIKE_SETTINGS = {
    "CreationProgram": "Organic Chemistry Tutor",
    "InterpretChemically": "yes",
    "FractionalWidths": "yes",
    "LabelFont": "3",
    "LabelSize": "11",
    "LabelFace": "96",
    "CaptionFont": "4",
    "CaptionSize": "10",
    "HashSpacing": "2.7",
    "MarginWidth": "2",
    "LineWidth": "0.85",
    "BoldWidth": "3.1",
    "BondLength": f"{BOND_LENGTH_PT:g}",
    "BondSpacing": "12",
    "ChainAngle": "120",
    "PrintMargins": "36 36 36 36",
}

BOND_DIR_TO_DISPLAY = {
    Chem.BondDir.BEGINWEDGE: "WedgeBegin",
    Chem.BondDir.BEGINDASH: "WedgedHashBegin",
}


def _fmt(v: float) -> str:
    return f"{v:.2f}".rstrip("0").rstrip(".")


def _bbox(
    points: list[tuple[float, float]], pad: float = BBOX_PAD
) -> tuple[float, float, float, float]:
    if not points:
        raise ValueError("cannot compute bounding box without points")
    xs = [x for x, _ in points]
    ys = [y for _, y in points]
    return (min(xs) - pad, min(ys) - pad, max(xs) + pad, max(ys) + pad)


def _bbox_s(bb: tuple[float, float, float, float]) -> str:
    return " ".join(_fmt(v) for v in bb)


def _root(doc_bbox: tuple[float, float, float, float] | None = None) -> etree._Element:
    attrs = dict(ACS_LIKE_SETTINGS)
    if doc_bbox is not None:
        attrs["BoundingBox"] = _bbox_s(doc_bbox)
    root = etree.Element("CDXML", **attrs)
    table = etree.SubElement(root, "colortable")
    for r, g, b in COLOR_TABLE:
        etree.SubElement(table, "color", r=f"{r:g}", g=f"{g:g}", b=f"{b:g}")
    fonts = etree.SubElement(root, "fonttable")
    etree.SubElement(fonts, "font", id="3", charset="iso-8859-1", name="Arial")
    etree.SubElement(fonts, "font", id="4", charset="iso-8859-1", name="Times New Roman")
    return root


def _page(
    root: etree._Element, page_id: int, bb: tuple[float, float, float, float]
) -> etree._Element:
    return etree.SubElement(
        root,
        "page",
        id=str(page_id),
        BoundingBox=_bbox_s(bb),
        HeaderPosition="36",
        FooterPosition="36",
        PrintTrimMarks="no",
        HeightPages="1",
        WidthPages="1",
    )


def _atom_attrs(atom: Chem.Atom, node_id: int, x: float, y: float, z: int) -> dict[str, str]:
    attrs = {"id": str(node_id), "p": f"{_fmt(x)} {_fmt(y)}", "Z": str(z), "AS": "N"}
    n = atom.GetAtomicNum()
    if n != 6:
        attrs["Element"] = str(n)
    if atom.GetIsotope():
        attrs["Isotope"] = str(atom.GetIsotope())
    if atom.GetFormalCharge():
        attrs["Charge"] = str(atom.GetFormalCharge())
    h = atom.GetTotalNumHs(includeNeighbors=False)
    if n != 6 or atom.GetFormalCharge() or atom.GetIsotope():
        attrs["NumHydrogens"] = str(h)
    return attrs


def _xy(z):
    return (_fmt(z.real), _fmt(z.imag))


def _box(points, pad=12):
    return _bbox([(p.real, p.imag) for p in points], pad)


def _label(node, a, size):
    """Preserve visible formal charge as well as the atom's chemical data."""
    isotope, charge = a.GetIsotope(), a.GetFormalCharge()
    h = a.GetTotalNumHs()
    if not (charge or isotope or (size <= 2 and a.GetAtomicNum() == 6 and h)):
        return
    t = etree.SubElement(node, "t", Justification="Left", LabelJustification="Auto")
    sym = a.GetSymbol()
    if sym == "H" and isotope in (2, 3):
        sym = "D" if isotope == 2 else "T"
    elif isotope:
        etree.SubElement(t, "s", font="3", size="11", face="64").text = str(isotope)
    text = sym + ("H" if h else "") + (str(h) if h > 1 else "")
    if abs(charge) == 1:
        text += "+" if charge > 0 else "-"
    etree.SubElement(t, "s", font="3", size="11", face="96").text = text
    if abs(charge) > 1:
        etree.SubElement(t, "s", font="3", size="11", face="64").text = str(abs(charge)) + (
            "+" if charge > 0 else "-"
        )


def _unspecified_geometry(mol):
    """Use a wavy adjacent bond when 2D coordinates alone would assign E/Z."""
    carriers = set()
    for candidate in Chem.FindPotentialStereo(Chem.Mol(mol)):
        if (
            candidate.type != Chem.StereoType.Bond_Double
            or candidate.specified != Chem.StereoSpecified.Unspecified
        ):
            continue
        bond = mol.GetBondWithIdx(candidate.centeredOn)
        ends = bond.GetBeginAtom(), bond.GetEndAtom()
        if all(atom.GetAtomicNum() == 6 for atom in ends) and not bond.IsInRing():
            # Avoid changing a stereocenter or a neighboring alkene's assignment.
            options = []
            for atom in ends:
                for link in atom.GetBonds():
                    other = link.GetOtherAtom(atom)
                    if (
                        link.GetBondType() == Chem.BondType.SINGLE
                        and link.GetBondDir() == Chem.BondDir.NONE
                        and not link.IsInRing()
                        and other.GetChiralTag() == Chem.ChiralType.CHI_UNSPECIFIED
                        and all(b.GetBondType() == Chem.BondType.SINGLE for b in other.GetBonds())
                    ):
                        options.append((other.GetDegree(), link.GetIdx()))
            if options:
                carriers.add(min(options)[1])
        for atom in ends:
            if atom.GetAtomicNum() == 8 and atom.GetFormalCharge() == 1:
                for link in atom.GetBonds():
                    if link.GetOtherAtom(atom).GetAtomicNum() == 1:
                        carriers.add(link.GetIdx())
    return carriers


def _fit_page(root, bb):
    """Keep wide panels on one printed page, including arrows and labels."""
    left, top, right, bottom = bb
    if left >= 0 and top >= 0 and right <= 512 and bottom <= 690:
        return
    scale = min(1.0, 512 / (right - left), 690 / (bottom - top))
    for item in root.iter():
        for key in (
            "BoundingBox",
            "p",
            "CurvePoints",
            "Center3D",
            "MajorAxisEnd3D",
            "MinorAxisEnd3D",
        ):
            if key in item.attrib:
                coords = item.get(key).split()
                for i in range(0, len(coords) - 1, 2):
                    coords[i] = _fmt((float(coords[i]) - left) * scale)
                    coords[i + 1] = _fmt((float(coords[i + 1]) - top) * scale)
                item.set(key, " ".join(coords))
        for key in (
            "BondLength",
            "LineWidth",
            "BoldWidth",
            "MarginWidth",
            "HashSpacing",
            "LabelSize",
            "CaptionSize",
            "size",
            "HeadSize",
        ):
            if key in item.attrib:
                size = float(item.get(key)) * scale
                item.set(key, str(round(size)) if key == "HeadSize" else _fmt(size))


def write(drawing) -> str:
    from .chemistry import identity

    mol, points = drawing.mol, drawing.xy
    unassigned = _unspecified_geometry(mol)
    visible = points + drawing.plus + [c.at(i / 20) for c in drawing.curves for i in range(21)]
    bb = _box(visible, 24)
    root = _root(bb)
    page = _page(root, 1, bb)
    ids = count(2)
    for members in Chem.GetMolFrags(mol):
        frag = etree.SubElement(
            page,
            "fragment",
            id=str(next(ids)),
            BoundingBox=_bbox_s(_box([points[i] for i in members])),
        )
        nodes = {}
        for i in members:
            a = mol.GetAtomWithIdx(i)
            p = points[i]
            nodes[i] = next(ids)
            attrs = _atom_attrs(a, nodes[i], p.real, p.imag, nodes[i])
            node = etree.SubElement(frag, "n", **attrs)
            _label(node, a, len(members))
        for bond in mol.GetBonds():
            i, j = bond.GetBeginAtomIdx(), bond.GetEndAtomIdx()
            if i not in nodes:
                continue
            n = str(next(ids))
            attrs = {
                "id": n,
                "Z": n,
                "B": str(nodes[i]),
                "E": str(nodes[j]),
                "BS": "N",
                "Order": str(int(bond.GetBondTypeAsDouble())),
            }
            display = BOND_DIR_TO_DISPLAY.get(bond.GetBondDir())
            if display:
                attrs["Display"] = display
            elif bond.GetIdx() in unassigned:
                attrs["Display"] = "Wavy"
            etree.SubElement(frag, "b", **attrs)
    for p in drawing.plus:
        t = etree.SubElement(
            page, "t", id=str(next(ids)), p=" ".join(_xy(p + 4j)), Justification="Center"
        )
        etree.SubElement(t, "s", font="3", size="13", face="0").text = "+"
    for c in drawing.curves:
        for p in c.dots:
            r = 0.76
            n = str(next(ids))
            etree.SubElement(
                page,
                "graphic",
                id=n,
                Z=n,
                GraphicType="Oval",
                OvalType="Filled",
                BoundingBox=_bbox_s(_box([p], r)),
                LineWidth="0.1",
                Center3D=" ".join((*_xy(p), "0")),
                MajorAxisEnd3D=" ".join((*_xy(p + r), "0")),
                MinorAxisEnd3D=" ".join((*_xy(p + r * 1j), "0")),
            )
        a, u, v, b = c.start, c.c1, c.c2, c.tip
        # The native full head extends beyond its last curve knot.
        b += 4.54 * (v - b) / abs(v - b)
        controls = (2 * a - u, a, u, v, b, 2 * b - v)
        n = str(next(ids))
        etree.SubElement(
            page,
            "curve",
            id=n,
            Z=n,
            CurveType="8",
            ArrowheadHead="Full",
            ArrowheadType="Solid",
            HeadSize="545",
            LineWidth="0.7",
            CurvePoints=" ".join(x for p in controls for x in _xy(p)),
        )
    _fit_page(root, bb)
    data = etree.tostring(
        root, encoding="UTF-8", xml_declaration=True, doctype="<!DOCTYPE CDXML>"
    ).decode()
    back = Chem.MolsFromCDXML(data, removeHs=False)
    expected = sorted(identity(mol).split("."))
    if sorted(identity(m) for m in back) != expected:
        raise ValueError(
            "The edited graph, charge or stereochemistry did not survive the CDXML check."
        )
    return data
