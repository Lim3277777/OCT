"""The two chemical events illustrated in the README. No network or editor required."""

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

EXAMPLES = {
    "2022 Q3": (
        "[CH2:1]=[CH:2][CH:3]=[CH2:4].[CH2:5]=[CH2:6]",
        "[CH2:1]1[CH:2]=[CH:3][CH2:4][CH2:5][CH2:6]1",
        ["1-2>2-3", "3-4>4-5", "5-6>1-6"],
    ),
    "2025 Q6": (
        "[CH2:1]=[C:2]([OH:3])[CH:4]([CH3:5])[CH3:6].[I:7][I:8]",
        "[CH2:1]([I:7])[C:2](=[OH+:3])[CH:4]([CH3:5])[CH3:6].[I-:8]",
        ["1-2>1-7", "7-8>8", "3>2-3"],
    ),
}


class FollowUp(unittest.TestCase):
    def test_diene_ends_face_the_alkene_even_with_reordered_arrows(self):
        before, after, moves = EXAMPLES["2022 Q3"]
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
        _, protonated, _ = EXAMPLES["2025 Q6"]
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
                "2022 Q3",
                "en",
                "Draw W and X.",
                "Which carbons form the double bond?",
                "The two inner carbons of the diene.",
                "Butadiene + ethene",
                "Cyclohexene",
                "The two ends of the diene each form a bond to ethene.",
            ),
            (
                "2025 Q6",
                "zh",
                "在高碘浓度下写出速率方程。",
                "羰基怎么变回来的？",
                "氧上的孤对电子形成了 C=O 的 π 键。",
                "B 与碘",
                "质子化的酮和碘离子",
                "氧再失去一个质子就得到 C。",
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
                    path = Path(root) / f"{lang}.html"
                    supplied = problem + " <img> &"
                    info = explain_mechanism(
                        title, answer, [event], str(path), lang, ref, problem=supplied
                    )
                    self.assertEqual(info["electron_pairs"], 3)
                    page = html.fromstring(path.read_text(encoding="utf-8"))
                    heading = page.find(".//h1")
                    self.assertEqual(heading.text, title)
                    self.assertEqual(heading.getprevious().text, supplied)
                    self.assertFalse(page.xpath("//p//img"))
                    self.assertEqual(page.xpath("//li/text()"), [answer, note])
                    self.assertEqual(len(page.xpath("//figure//img")), 2)
