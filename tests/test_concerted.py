"""Peracid transfer must fit in one panel, including the migrating hydrogen."""

import unittest

from oct_tutor.cdxml import write
from oct_tutor.chemistry import verify
from oct_tutor.layout import _clear_skeleton, _distance, layout

PEROXY = "[CH3:22][C:30](=[O:29])[O:44][O:6][H:17]"
ACID = "[CH3:22][C:30](=[O:44])[O:29][H:17]"
MOVES = ["8-2>8-6", "6-17>6-2", "44-6>30-44", "30-29>29-17"]


class ConcertedTransfer(unittest.TestCase):
    def check_panel(self, before, after, moves):
        step = verify(before, after, moves)
        drawing = layout(step.before, step.arrows)
        self.assertTrue(_clear_skeleton(drawing.mol, drawing.xy))
        self.assertEqual(len(drawing.curves), 4)
        self.assertEqual(write(drawing).count('ArrowheadHead="Full"'), 4)
        positions = {a.GetAtomMapNum(): drawing.xy[a.GetIdx()] for a in step.before.GetAtoms()}
        edges = [
            (positions[b.GetBeginAtom().GetAtomMapNum()], positions[b.GetEndAtom().GetAtomMapNum()])
            for b in step.before.GetBonds()
        ]
        previous = []
        for curve, (src, dst) in zip(drawing.curves, step.arrows, strict=True):
            tail = sum(positions[k] for k in src) / 2
            head = (
                sum(positions[k] for k in dst) / 2
                if set(dst) == {30, 44}
                else positions[next(iter(set(dst) - set(src)))]
            )
            self.assertLess(abs(curve.start - tail), 5)
            self.assertLess(abs(curve.tip - head), 9)
            arc = [curve.at(i / 200) for i in range(201)]
            self.assertGreater(min(_distance(p, a, b) for a, b in edges for p in arc), 1)
            if previous:
                self.assertGreater(min(abs(p - q) for p in arc for q in previous), 4)
            previous.extend(arc)

    def test_linear_and_cyclic_substrates_in_either_order(self):
        for alkene, epoxide in [
            ("[CH2:8]=[CH2:2]", "[CH2:8]1[CH2:2][O:6]1"),
            ("[CH3:9][CH:8]=[CH:2][CH3:4]", "[CH3:9][CH:8]1[CH:2]([CH3:4])[O:6]1"),
            (
                "[CH:8]1=[CH:2][CH2:9][CH2:10][CH2:11][CH2:12]1",
                "[CH:8]1([O:6]2)[CH:2]2[CH2:9][CH2:10][CH2:11][CH2:12]1",
            ),
        ]:
            with self.subTest(alkene=alkene):
                self.check_panel(alkene + "." + PEROXY, epoxide + "." + ACID, MOVES)
                self.check_panel(PEROXY + "." + alkene, ACID + "." + epoxide, MOVES[::-1])
