"""核对采集端提供的样本协议。"""
import unittest

import numpy

from materials import manifest, read


class CaptureTest(unittest.TestCase):
    def test_capture_examples(self):
        events = manifest()
        tensors = {name: read(name) for name in events['tensors']}
        self.assertTrue(tensors["samples"][0,1] < 0 and tensors["samples"][1,1] > 0.9)
        self.assertTrue(len(events["query_spaces"]["model"]) == tensors["templates"].shape[1]+1)

    def test_archives_identify_each_spatial_cell(self):
        events = manifest()
        archived = read("axial_buckets")
        self.assertEqual(archived.shape[1], 3)
        self.assertEqual(set(archived[:, 0]), set(events["cell_groups"]["aggregate"]))
        edges = events["old_spaces"]["axis"]
        for cell in events["cell_groups"]["aggregate"]:
            rows = archived[archived[:, 0] == cell]
            self.assertEqual(rows[:, 1].tolist(), list(range(len(edges) - 1)))
            self.assertTrue(numpy.all(rows[:, 2] >= 0))
            self.assertGreater(numpy.sum(rows[:, 2]), 0)
