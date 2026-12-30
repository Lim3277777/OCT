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

# The exam provides a choice of reagents. The isotope is a tracer for the reader.
# One orientation of the imidate C=N is used for drawing, without assigning selectivity.
START = "[C:1]1(=[O:2])[CH2:3][CH2:4][CH2:5][CH2:6]1.[13C-:7]#[N+:8][CH2:9][CH2:10][CH3:11].[H:16][O:12][C:13](=[O:14])[CH3:15]"
ION_PAIR = "[C:1]1([O:2][H:16])([CH2:3][CH2:4][CH2:5][CH2:6]1)[13C:7]#[N+:8][CH2:9][CH2:10][CH3:11].[O-:12][C:13](=[O:14])[CH3:15]"
IMIDATE = "[C:1]1([O:2][H:16])([CH2:3][CH2:4][CH2:5][CH2:6]1)/[13C:7](=[N:8]/[CH2:9][CH2:10][CH3:11])[O:12][C:13](=[O:14])[CH3:15]"
EXAMPLES = {
    "2026 Q2 addition": (START, ION_PAIR, ["7>1-7", "1-2>2-16", "12-16>12"]),
    "2026 Q2 capture": (ION_PAIR, IMIDATE, ["12>7-12", "7-8>8"]),
    "2025 Q6": (
        "[CH2:1]=[C:2]([OH:3])[CH:4]([CH3:5])[CH3:6].[I:7][I:8]",
        "[CH2:1]([I:7])[C:2](=[OH+:3])[CH:4]([CH3:5])[CH3:6].[I-:8]",
        ["1-2>1-7", "7-8>8", "3>2-3"],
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
                "2026 Q2 addition",
                "en",
                "Count the possible Passerini products.",
                "Which two carbons form the new bond?",
                "The isocyanide carbon bonds to the carbonyl carbon of cyclopentanone.",
                "Three reactants",
                "Nitrilium and acetate",
                "The ring carbon gains a bond to the labeled carbon as the C=O becomes C–OH.",
            ),
            (
                "2026 Q2 capture",
                "en",
                "Count the possible Passerini products.",
                "How does the labeled carbon get its oxygen?",
                "An oxygen of acetate attacks the nitrilium carbon.",
                "Nitrilium and acetate",
                "Imidate",
                "One pair from the triple bond moves to nitrogen, neutralizing its charge.",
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
