"""Legibility checks for both products and electron-flow panels."""

import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from rdkit.Chem import rdDepictor

from oct_tutor.cdxml import write
from oct_tutor.chemistry import parse
from oct_tutor.layout import _clear_skeleton, _Crowded, _curves, layout


class LayoutTests(unittest.TestCase):
    def test_wide_panel_keeps_last_fragment_and_arrow_on_page(self):
        mol = parse("[OH-:1].[CH3:2][Br:3]." + "C" * 21 + "Cl")
        drawing = layout(mol, [((1,), (1, 2)), ((2, 3), (3,))])
        self.assertGreater(max(z.real for z in drawing.xy), 512)
        root = ElementTree.fromstring(write(drawing))
        left, top, right, bottom = map(float, root.find("page").get("BoundingBox").split())
        self.assertTrue(0 <= left < right <= 512 and 0 <= top < bottom <= 690)
        nodes = root.findall(".//n")
        self.assertEqual(len(nodes), mol.GetNumAtoms())
        self.assertEqual(len(root.findall(".//curve")), 2)
        for node in nodes:
            x, y = map(float, node.get("p").split())
            self.assertTrue(left < x < right and top < y < bottom)
        start = list(map(float, root.find(".//curve").get("CurvePoints").split()))[2:4]
        atom = list(map(float, nodes[0].get("p").split()))
        self.assertLess(abs(complex(*start) - complex(*atom)), float(root.get("BondLength")) / 2)

    def test_crossing_in_product_triggers_new_layout(self):
        mol = parse("CCCC")
        rdDepictor.Compute2DCoords(mol)
        crossed = [0j, 30 + 30j, 30j, 30 + 0j]
        clean = [0j, 26 + 15j, 52 + 0j, 78 + 15j]
        # Endpoints are well separated even in the crossed drawing.
        self.assertFalse(_clear_skeleton(mol, crossed))
        with patch("oct_tutor.layout._arrange", side_effect=[(crossed, []), (clean, [])]):
            self.assertEqual(layout(mol).xy, clean)
        with (
            patch("oct_tutor.layout._arrange", return_value=(crossed, [])),
            self.assertRaisesRegex(_Crowded, "Overlapping"),
        ):
            layout(mol)

    def test_atom_sitting_on_unrelated_bond(self):
        self.assertFalse(_clear_skeleton(parse("CC.O"), [0j, 30 + 0j, 15 + 1j]))

    def test_long_arrow_cannot_jump_across_a_bond(self):
        mol = parse("[OH-:1].[CH3:2][Br:3].CCCCCCCCC")
        ids = {i + 1: i for i in range(mol.GetNumAtoms())}
        # The wall blocks both sides of every arc, between the old sampling points.
        points = [0j, 400 + 0j, 430 + 0j] + [206 + j * 30j for j in range(-4, 5)]
        with self.assertRaises(_Crowded):
            _curves(mol, points, ids, [((1,), (1, 2))], [])

    def test_mapped_ring_stays_aligned_across_reordered_inputs(self):
        first = parse("[CH:1]1([F:7])[CH2:2][CH2:3][CH2:4][CH2:5][CH2:6]1")
        second = parse("[CH2:4]1[CH2:3][CH2:2][CH:1]([F:7])[CH2:6][CH2:5]1.[Cl-:8]")
        views = {}
        basis = []
        for source in (first, second):
            drawing = layout(source, views=views)
            write(drawing)
            p = {a.GetAtomMapNum(): drawing.xy[a.GetIdx()] for a in source.GetAtoms()}
            basis.append([p[k] - p[1] for k in range(2, 7)])
        for a, b in zip(*basis):
            self.assertAlmostEqual(abs(a - b), 0, places=5)
