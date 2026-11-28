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
        self.assertTrue(numpy.sum(tensors["axial_buckets"][:,1]) > 0)
