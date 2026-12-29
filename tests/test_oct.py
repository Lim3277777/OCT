"""Small offline checks for electron accounting and editable structures."""

import unittest
from xml.etree import ElementTree as ET

from rdkit import Chem

from oct_tutor.cdxml import write
from oct_tutor.chemistry import check_step, identity, inspect_structure, parse, verify
from oct_tutor.layout import layout

SUBSTRATES = "[OH-:1].[CH3:2][Br:3]"
PRODUCTS = "[OH:1][CH3:2].[Br-:3]"
ARROWS = ["1>1-2", "2-3>3"]


class ElectronPairs(unittest.TestCase):
    def test_concerted_moves_have_no_order(self):
        for moves in (ARROWS, ARROWS[::-1]):
            result = check_step(SUBSTRATES, PRODUCTS, moves)
            self.assertTrue(result["balanced"])
            self.assertEqual(result["charge"], -1)
            self.assertEqual(len(result["bonds"]), 2)

    def test_omitted_reversed_and_misdirected_arrows(self):
        for moves in (ARROWS[:1], ["1-2>1", "2-3>3"], ["1>1-2", "2-3>2"]):
            with self.subTest(moves=moves):
                result = check_step(SUBSTRATES, PRODUCTS, moves)
                self.assertFalse(result["balanced"])
                self.assertTrue(result["feedback"])

    def test_explicit_deuterium_transfer(self):
        before = "[NH3:1].[2H:2][Cl:3]"
        after = "[NH3+:1][2H:2].[Cl-:3]"
        self.assertTrue(check_step(before, after, ARROWS)["balanced"])
        lost_label = after.replace("2H", "H")
        self.assertFalse(check_step(before, lost_label, ARROWS)["balanced"])

    def test_duplicate_or_missing_labels(self):
        for before in ("[OH-:1].[CH3:1][Br:3]", "[OH-:1].C[Br:3]"):
            self.assertFalse(check_step(before, PRODUCTS, ARROWS)["balanced"])

    def test_unpaired_electrons_need_a_different_model(self):
        with self.assertRaises(ValueError):
            parse("[CH3]")


class EditableStructures(unittest.TestCase):
    def test_aromatic_input_preserves_existing_atom_labels(self):
        info = inspect_structure("c1ccccc1[OH:4]")
        self.assertEqual(info["formula"], "C6H6O")
        self.assertNotIn(4, info["new_local_labels"])
        self.assertEqual(len({a["id"] for a in info["atoms"]}), 7)

    def test_isotopes_stereo_and_aromatic_ring_survive_round_trip(self):
        for smiles in ("[2H]OC", "C[C@H](F)Cl", "F/C=C/Br", "c1ccccc1"):
            with self.subTest(smiles=smiles):
                source = parse(smiles)
                xml = write(layout(source))
                (copy,) = Chem.MolsFromCDXML(xml, removeHs=False)
                self.assertEqual(identity(copy), identity(source))
                self.assertNotIn('Order="1.5"', xml)

    def test_ionic_labels_are_visible(self):
        xml = write(layout(parse("[H+].[OH-].[NH4+].[Br-]")))
        nodes = ET.fromstring(xml).findall(".//n")
        self.assertEqual([n.get("Charge") for n in nodes], ["1", "-1", "1", "-1"])
        self.assertEqual(
            ["".join(n.itertext()).strip() for n in nodes], ["H+", "OH-", "NH4+", "Br-"]
        )

    def test_lone_pair_and_both_arrows_in_xml(self):
        step = verify(SUBSTRATES, PRODUCTS, ARROWS)
        xml = ET.fromstring(write(layout(step.before, step.arrows)))
        self.assertEqual(len(xml.findall(".//graphic[@GraphicType='Oval']")), 2)
        self.assertEqual(len(xml.findall(".//curve[@ArrowheadHead='Full']")), 2)


if __name__ == "__main__":
    unittest.main()
