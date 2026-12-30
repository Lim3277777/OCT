"""Five offline regression cases for charge, arrow direction and stereochemistry.

The reference transformations are adapted from 2022 International Chemistry
Olympiad problem 9. All atom maps and electron moves are local test inputs.
"""

import unittest

from rdkit import Chem

from oct_tutor.cdxml import write
from oct_tutor.chemistry import check_step, verify
from oct_tutor.layout import layout

EVENTS = {
    "18-alkoxide": (
        "[CH3:18][O-:19].[OH:1][CH2:2][C@@H:3]([O:4][H:17])[CH2:5][O:6][S:7](=[O:8])(=[O:9])[c:10]1[cH:11][cH:12][c:13]([CH3:14])[cH:15][cH:16]1",
        "[CH3:18][O:19][H:17].[OH:1][CH2:2][C@@H:3]([O-:4])[CH2:5][O:6][S:7](=[O:8])(=[O:9])[c:10]1[cH:11][cH:12][c:13]([CH3:14])[cH:15][cH:16]1",
        ["19>17-19", "4-17>4"],
    ),
    "alkoxide-19": (
        "[OH:1][CH2:2][C@@H:3]([O-:4])[CH2:5][O:6][S:7](=[O:8])(=[O:9])[c:10]1[cH:11][cH:12][c:13]([CH3:14])[cH:15][cH:16]1",
        "[OH:1][CH2:2][C@@H:3]1[CH2:5][O:4]1.[O-:6][S:7](=[O:8])(=[O:9])[c:10]1[cH:11][cH:12][c:13]([CH3:14])[cH:15][cH:16]1",
        ["4>4-5", "5-6>6"],
    ),
    "III-II": (
        "[OH:1][CH2:2][CH2:3][OH:4].[C:5]([CH3:6])([CH3:7])=[O+:8][CH3:9]",
        "[OH:1][CH2:2][CH2:3][OH+:4][C:5]([CH3:6])([CH3:7])[O:8][CH3:9]",
        ["4>4-5", "5-8>8"],
    ),
    "I-V": (
        "[OH:1][CH2:2][CH2:3][O:4][C:5]([CH3:6])([CH3:7])[OH+:8][CH3:9]",
        "[OH:1][CH2:2][CH2:3][O+:4]=[C:5]([CH3:6])[CH3:7].[OH:8][CH3:9]",
        ["4>4-5", "5-8>8"],
    ),
    "V-IV": (
        "[OH:1][CH2:2][CH2:3][O+:4]=[C:5]([CH3:6])[CH3:7]",
        "[OH+:1]1[CH2:2][CH2:3][O:4][C:5]1([CH3:6])[CH3:7]",
        ["1>1-5", "4-5>4"],
    ),
}


class ArrowChecks(unittest.TestCase):
    def test_ring_closure_preserves_the_neighboring_stereocenter(self):
        event = verify(*EVENTS["alkoxide-19"])
        self.assertEqual({tuple(c["atoms"]) for c in event.changes}, {(4, 5), (5, 6)})
        for molecule, arrows in ((event.before, event.arrows), (event.after, [])):
            center = next(a for a in molecule.GetAtoms() if a.GetAtomMapNum() == 3)
            self.assertEqual({a.GetAtomMapNum() for a in center.GetNeighbors()}, {2, 4, 5})
            self.assertEqual(center.GetTotalNumHs(), 1)
            # The wedge may move. Read back the stereochemistry in this specific example.
            fragments = Chem.MolsFromCDXML(write(layout(molecule, arrows)), removeHs=False)
            labels = [
                label
                for fragment in fragments
                for _, label in Chem.FindMolChiralCenters(
                    fragment, includeUnassigned=True, useLegacyImplementation=False
                )
            ]
            self.assertEqual(labels, ["R"])

    def test_reference_and_reordered_arrows(self):
        for event, (before, after, arrows) in EVENTS.items():
            for moves in (arrows, list(reversed(arrows))):
                with self.subTest(event=event, moves=moves):
                    self.assertTrue(check_step(before, after, moves)["balanced"])

    def test_one_changed_arrow(self):
        counts = {"omitted": 0, "reversed": 0, "wrong_atom": 0}
        for event, (before, after, arrows) in EVENTS.items():
            for i, arrow in enumerate(arrows):
                start, end = arrow.split(">")
                changes = {"omitted": [], "reversed": [f"{end}>{start}"]}
                if "-" in start and "-" not in end:
                    (other,) = set(start.split("-")) - {end}
                    changes["wrong_atom"] = [f"{start}>{other}"]
                for kind, replacement in changes.items():
                    moves = arrows[:i] + replacement + arrows[i + 1 :]
                    with self.subTest(event=event, change=kind, moves=moves):
                        self.assertFalse(check_step(before, after, moves)["balanced"])
                    counts[kind] += 1
        self.assertEqual(counts, {"omitted": 10, "reversed": 10, "wrong_atom": 5})
