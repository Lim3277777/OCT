"""Electron transfers illustrated in the README. No network or editor required."""

import os
import unittest
from itertools import permutations
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from lxml import html

from oct_tutor.cdxml import write
from oct_tutor.chemistry import check_step, verify
from oct_tutor.explain import Event, explain_mechanism
from oct_tutor.layout import layout

# Use methyl for the unchanged R′ in the teaching diagram so every atom is explicit.
# The C=N orientation illustrates one drawing of the imidate.
START = "[CH:1](=[O:2])[CH3:3].[C-:7]#[N+:8][CH:9]1[CH2:10][CH2:11]1.[H:16][O:12][C:13](=[O:14])[CH3:15]"
ION_PAIR = "[CH:1]([O:2][H:16])([CH3:3])[C:7]#[N+:8][CH:9]1[CH2:10][CH2:11]1.[O-:12][C:13](=[O:14])[CH3:15]"
IMIDATE = "[CH:1]([O:2][H:16])([CH3:3])/[C:7](=[N:8]/[CH:9]1[CH2:10][CH2:11]1)[O:12][C:13](=[O:14])[CH3:15]"
EXAMPLES = {
    "2026 Q2(g) addition": (START, ION_PAIR, ["7>1-7", "1-2>2-16", "12-16>12"]),
    "2026 Q2(g) capture": (ION_PAIR, IMIDATE, ["12>7-12", "7-8>8"]),
    "2020 Q3(e)": (
        "[CH3:1][CH2:8]/[CH:2]=[CH:3]/[O-:4].[CH:5](=[O:6])[CH2:7][CH2:9][CH3:10]",
        "[CH3:1][CH2:8][CH:2]([CH:3]=[O:4])[CH:5]([O-:6])[CH2:7][CH2:9][CH3:10]",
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

    def test_keep_an_assignment_separate_from_a_student_question(self):
        cases = [
            (
                "2026 Q2(g) addition",
                "en",
                "Draw the three starting materials for E.",
                "Which two carbons form the new bond?",
                "The isocyanide carbon bonds to the aldehyde carbon.",
                "Three reactants",
                "Nitrilium and acetate",
                "The aldehyde C=O becomes C–OH as the new C–C bond forms.",
            ),
            (
                "2026 Q2(g) capture",
                "en",
                "Draw the three starting materials for E.",
                "Where does the amide oxygen come from?",
                "An oxygen of acetate bonds to the nitrilium carbon.",
                "Nitrilium and acetate",
                "Imidate",
                "That oxygen stays on the same carbon when the acetyl group transfers.",
            ),
            (
                "2020 Q3(e)",
                "zh",
                "推断 E 和 F 的结构。",
                "两分子丁醛中，哪两个碳连起来？",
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
                    self.assertEqual(page.xpath("//li/text()"), [answer, note])
                    self.assertEqual(len(page.xpath("//figure//img")), 2)
