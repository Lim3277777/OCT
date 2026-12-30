"""Electron transfers illustrated in the README. No network or editor required."""

import os
import unittest
from itertools import combinations, pairwise, permutations
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from lxml import html

from oct_tutor.cdxml import write
from oct_tutor.chemistry import check_step, verify
from oct_tutor.explain import Event, explain_mechanism
from oct_tutor.layout import _distance, layout

# In the tests, methyl occupies only the undefined R on the fused-ring nitrogen.
# No part of the carbon skeleton shown in the exam is contracted.
SIDE = (
    "[CH:30]([CH2:31][CH2:32][CH3:33])[NH:34][C:35](=[O:36])"
    "[CH:37]1[N:38]([CH3:39])[CH2:40][CH:41]2[CH2:42][CH2:43][CH2:44][CH:45]21"
)
RING = "[CH:9]1[CH2:10][CH2:11]1"
ACID = "[H:24][O:20][C:21](=[O:22])[CH3:23]"
ACID_SWAP = "[H:16][O:22][C:21](=[O:20])[CH3:23]"
START = f"[CH:1](=[O:2]){SIDE}.[C-:7]#[N+:8]{RING}.[H:16][O:12][C:13](=[O:14])[CH3:15]"
ION_PAIR = f"[CH:1]([O:2][H:16])({SIDE})[C:7]#[N+:8]{RING}.[O-:12][C:13](=[O:14])[CH3:15]"
IMIDATE = f"[CH:1]([O:2][H:16])({SIDE})/[C:7](=[N:8]/{RING})[O:12][C:13](=[O:14])[CH3:15]"
CYCLIC = f"[CH:1]3({SIDE})/[C:7](=[N:8]/{RING})[O:12][C:13]([O:14][H:24])([CH3:15])[O:2]3"
PRODUCT = f"[CH:1]([O:2][C:13](=[O:14])[CH3:15])({SIDE})[C:7](=[O:12])[N:8]([H:16]){RING}"

BUTANAL = "[CH3:1][CH2:8][CH:2]([H:11])[CH:3]=[O:4]"
ENOLATE = "[CH3:1][CH2:8]/[CH:2]=[CH:3]/[O-:4]"
SECOND = "[CH:5](=[O:6])[CH2:7][CH2:9][CH3:10]"
ALK = "[CH3:1][CH2:8][CH:2]([CH:3]=[O:4])[CH:5]([O-:6])[CH2:7][CH2:9][CH3:10]"
ALDOL = ALK.replace("[O-:6]", "[O:6][H:11]")
ALPHA_H = ALDOL.replace("[CH:2]", "[C:2]([H:13])")
BASE = "[OH-:12]"
WATER = "[OH:12][H:11]"
E1CB = "[CH3:1][CH2:8]/[C:2](=[CH:3]/[O-:4])[CH:5]([O:6][H:11])[CH2:7][CH2:9][CH3:10]"
ENAL = "[CH3:1][CH2:8][C:2]([CH:3]=[O:4])=[CH:5][CH2:7][CH2:9][CH3:10].[O-:6][H:11]"
EXAMPLES = {
    "2026 Q2(g) addition": (START, ION_PAIR, ["7>1-7", "1-2>2-16", "12-16>12"]),
    "2026 Q2(g) capture": (ION_PAIR, IMIDATE, ["12>7-12", "7-8>8"]),
    "2026 Q2(g) cyclization": (
        IMIDATE + "." + ACID,
        CYCLIC + "." + ACID_SWAP,
        ["2-16>2-13", "13-14>14-24", "20-24>20-21", "21-22>22-16"],
    ),
    "2026 Q2(g) ring opening": (
        CYCLIC + "." + ACID_SWAP,
        PRODUCT + "." + ACID,
        ["14-24>13-14", "12-13>7-12", "7-8>8-16", "16-22>21-22", "20-21>20-24"],
    ),
    "2020 Q3(e) enolization": (
        BUTANAL + "." + BASE,
        ENOLATE + "." + WATER,
        ["12>11-12", "2-11>2-3", "3-4>4"],
    ),
    "2020 Q3(e)": (
        ENOLATE + "." + SECOND,
        ALK,
        ["4>3-4", "2-3>2-5", "5-6>6"],
    ),
    "2020 Q3(e) protonation": (
        ALK + "." + WATER,
        ALDOL + "." + BASE,
        ["6>6-11", "11-12>12"],
    ),
    "2020 Q3(e) deprotonation": (
        ALPHA_H + "." + BASE,
        E1CB + ".[OH:12][H:13]",
        ["12>12-13", "2-13>2-3", "3-4>4"],
    ),
    "2020 Q3(e) elimination": (
        E1CB,
        ENAL,
        ["4>3-4", "2-3>2-5", "5-6>6"],
    ),
}


class FollowUp(unittest.TestCase):
    def test_diene_ends_face_the_alkene_even_with_reordered_arrows(self):
        before = "[CH2:1]=[CH:2][CH:3]=[CH2:4].[CH2:5]=[CH2:6]"
        after = "[CH2:1]1[CH:2]=[CH:3][CH2:4][CH2:5][CH2:6]1"
        moves = ["1-2>2-3", "3-4>4-5", "5-6>1-6"]
        for substituent in ("[CH:2]", "[C:2]([CH3:7])"):
            step = verify(
                before.replace("[CH:2]", substituent),
                after.replace("[CH:2]", substituent),
                moves,
            )
            indices = {a.GetAtomMapNum(): a.GetIdx() for a in step.before.GetAtoms()}
            for order in permutations(step.arrows):
                picture = layout(step.before, list(order))
                a, b, c, d, e, f = (picture.xy[indices[i]] for i in range(1, 7))
                self.assertGreater(((a - b) / (c - b)).imag * ((d - c) / (c - b)).imag, 0)
                self.assertLess(abs(a - f), abs(a - e))
                self.assertLess(abs(d - e), abs(d - f))
                self.assertEqual(len(picture.curves), 3)

    def test_explicit_proton_does_not_assign_carbonyl_geometry(self):
        # Water is an illustrative acceptor, not a solvent assignment from the exam.
        protonated = "[CH2:1]([I:7])[C:2](=[OH+:3])[CH:4]([CH3:5])[CH3:6].[I-:8]"
        step = verify(
            protonated.replace("[OH+:3]", "[O+:3][H:9]") + ".[OH2:10]",
            protonated.replace("[OH+:3]", "[O:3]") + ".[OH2+:10][H:9]",
            ["10>9-10", "3-9>3"],
        )
        # Each write verifies the molecular identity after reading it back.
        self.assertIn('Display="Wavy"', write(layout(step.before, step.arrows)))
        self.assertNotIn('Display="Wavy"', write(layout(step.after)))

    def test_all_steps_can_be_drawn_and_read_back(self):
        for name, (before, after, moves) in EXAMPLES.items():
            with self.subTest(name=name):
                step = verify(before, after, moves)
                panel = layout(step.before, step.arrows)
                self.assertEqual(len(panel.curves), len(moves))
                paths = [[c.at(i / 100) for i in range(101)] for c in panel.curves]
                for path in paths:
                    for bond in panel.mol.GetBonds():
                        a = panel.xy[bond.GetBeginAtomIdx()]
                        b = panel.xy[bond.GetEndAtomIdx()]
                        self.assertGreater(min(_distance(z, a, b) for z in path), 1.0)
                for first, second in combinations(paths, 2):
                    self.assertGreater(min(abs(a - b) for a in first for b in second), 3.5)
                write(panel)
                write(layout(step.after))

    def test_an_unspecified_alkene_stays_unspecified(self):
        step = verify(*EXAMPLES["2020 Q3(e) elimination"])
        self.assertIn('Display="Wavy"', write(layout(step.after)))
        self.assertNotIn('Display="Wavy"', write(layout(step.before)))

    def test_every_intermediate_carries_forward(self):
        for start, end in [(0, 4), (4, 9)]:
            series = list(EXAMPLES.values())[start:end]
            for before, after in pairwise(series):
                # Reagents may join and leave. The largest fragment must persist.
                # Normalize the alpha hydrogen made explicit before elimination.
                self.assertEqual(self._main_fragment(before[1]), self._main_fragment(after[0]))

    @staticmethod
    def _main_fragment(state):
        from rdkit import Chem

        from oct_tutor.chemistry import parse

        mol = parse(state, mapped=True)
        main = max(Chem.GetMolFrags(mol, asMols=True), key=lambda m: m.GetNumHeavyAtoms())
        return Chem.MolToSmiles(Chem.RemoveHs(main))

    def test_each_arrow_accounts_for_a_change(self):
        for ref, (before, after, moves) in EXAMPLES.items():
            with self.subTest(ref=ref):
                for order in permutations(moves):
                    self.assertTrue(check_step(before, after, list(order))["balanced"])
                for i, arrow in enumerate(moves):
                    tail, head = arrow.split(">")
                    for replacement in ([], [f"{head}>{tail}"]):
                        wrong = moves[:i] + replacement + moves[i + 1 :]
                        self.assertFalse(check_step(before, after, wrong)["balanced"])

    def test_assignment_and_explanation_have_distinct_roles(self):
        cases = [
            (
                "2026 Q2(g) addition",
                "en",
                "Draw the three starting materials for E.",
                "The new carbon–carbon bond in E",
                "The isocyanide carbon bonds to the aldehyde carbon.",
                "Three reactants",
                "Nitrilium and acetate",
                "The aldehyde C=O becomes C–OH as the new C–C bond forms.",
            ),
            (
                "2026 Q2(g) capture",
                "en",
                "Draw the three starting materials for E.",
                "The origin of the amide oxygen",
                "An oxygen of acetate bonds to the nitrilium carbon.",
                "Nitrilium and acetate",
                "Imidate",
                "That oxygen stays on the same carbon when the acetyl group transfers.",
            ),
            (
                "2020 Q3(e)",
                "zh",
                "推断 E 和 F 的结构。",
                "丁醛缩合时碳链的连接位置",
                "第一分子的 α 碳和第二分子的羰基碳成键。",
                "烯醇负离子和丁醛",
                "醇盐",
                "第二分子原来的羰基氧得到一对 π 电子，带一个负电荷。",
            ),
        ]
        with TemporaryDirectory() as root, patch.dict(os.environ):
            os.environ.pop("OCT_RENDERER", None)
            for ref, lang, problem, title, answer, left, right, note in cases:
                with self.subTest(ref=ref):
                    before, after, moves = EXAMPLES[ref]
                    event = Event(
                        before=before,
                        after=after,
                        moves=moves,
                        left=left,
                        right=right,
                        notes=[note],
                    )
                    path = Path(root) / f"{ref}-{lang}.html"
                    supplied = problem + " <img> &"
                    info = explain_mechanism(
                        title, answer, [event], str(path), lang, ref, problem=supplied
                    )
                    self.assertEqual(info["electron_pairs"], len(moves))
                    page = html.fromstring(path.read_text(encoding="utf-8"))
                    heading = page.find(".//h1")
                    self.assertEqual(heading.text, title)
                    self.assertEqual(heading.getprevious().text, supplied)
                    self.assertFalse(page.xpath("//p//img"))
                    self.assertEqual(page.xpath("//section/p/text()"), [note, answer])
                    self.assertEqual(len(page.xpath("//figure//img")), 2)
