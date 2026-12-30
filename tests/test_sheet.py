"""The answer page contains only the branded figure and its explanation."""

import os
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from lxml import html

from oct_tutor.explain import Event, explain_mechanism


class AnswerSheet(unittest.TestCase):
    def test_offline_bilingual_figure(self):
        event = Event(
            before="[OH-:1].[CH3:2][Br:3]",
            after="[OH:1][CH3:2].[Br-:3]",
            moves=["1>1-2", "2-3>3"],
            left="A",
            right="B",
            notes=["1 < 2", "2 > 1"],
        )
        with TemporaryDirectory() as folder, patch.dict(os.environ):
            os.environ.pop("OCT_RENDERER", None)
            for language, tag in (("zh", "zh-Hans"), ("en", "en")):
                target = Path(folder) / f"{language}.html"
                result = explain_mechanism(
                    "A → B", "Result", [event], str(target), language, "<test>"
                )
                text = target.read_text(encoding="utf-8")
                page = html.fromstring(text)
                self.assertEqual(result["electron_pairs"], 2)
                self.assertEqual(page.get("lang"), tag)
                self.assertEqual(
                    page.findtext(".//header/div/strong"), "OCT · Organic Chemistry Tutor"
                )
                self.assertEqual(page.findtext(".//header/b"), "<test>")
                self.assertEqual(len(page.xpath("//figure//img")), 2)
                self.assertTrue(
                    all(
                        e.get("src").startswith("data:image/png;base64,")
                        for e in page.xpath("//img")
                    )
                )
                self.assertFalse(page.xpath("//a | //script | //footer | //test"))
                self.assertNotIn("cdxml", page.text_content().lower())
                self.assertEqual(page.xpath("//section/p/text()"), ["1 < 2", "2 > 1", "Result"])

    def test_explanation_length_is_independent_of_arrow_count(self):
        with TemporaryDirectory() as folder, patch.dict(os.environ):
            os.environ.pop("OCT_RENDERER", None)
            for n in (1, 3):
                notes = [f"Evidence {i}" for i in range(n)]
                step = Event(
                    before="[OH-:1].[CH3:2][Br:3]",
                    after="[OH:1][CH3:2].[Br-:3]",
                    moves=["1>1-2", "2-3>3"],
                    left="A",
                    right="B",
                    notes=notes,
                )
                target = Path(folder) / f"{n}.html"
                result = explain_mechanism(
                    "Site of attack", "The methyl carbon.", [step], str(target)
                )
                self.assertEqual(result["electron_pairs"], 2)
                tree = html.fromstring(target.read_text(encoding="utf-8"))
                self.assertEqual(tree.xpath("//section/p/text()"), [*notes, "The methyl carbon."])
