import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from lib_ml import average_precision, group_split, iou, metrics


class CoreTests(unittest.TestCase):
    def test_iou(self):
        self.assertAlmostEqual(iou((0, 0, 3, 3), (1, 0, 4, 3)), .5)
        self.assertEqual(iou((0, 0, 1, 1), (2, 2, 3, 3)), 0)
        with self.assertRaises(ValueError):
            iou((0, 0, 0, 1), (0, 0, 1, 1))

    def test_metrics(self):
        self.assertEqual(metrics(3, 1, 1, 10),
                         dict(precision=.75, recall=.75, f1=.75, fp_per_frame=.1))
        self.assertIsNone(metrics(0, 0, 0, 0)["recall"])

    def test_split(self):
        groups = list("aabbccddeeff")
        split = group_split(groups)
        self.assertEqual(split, group_split(groups))
        self.assertEqual(sorted(sum(split.values(), [])), list(range(len(groups))))
        sets = [{groups[i] for i in rows} for rows in split.values()]
        self.assertEqual(sum(map(len, sets)), len(set(groups)))

    def test_ap(self):
        self.assertAlmostEqual(average_precision([1, 0, 1], [0, 1, 0], 2), 5 / 6)
        self.assertEqual(average_precision([], [], 2), 0)
        self.assertEqual(average_precision([2], [0], 2), 1)
        with self.assertRaises(ValueError):
            average_precision([3], [0], 2)
