import math
import unittest
from NgramLM import NgramLM

class TestNgramLM(unittest.TestCase):

    def test_addNgramProb(self):
        lm = NgramLM(3)
        lm.addNgramProb(['a', 'b', 'word'], math.log10(0.2))
        lm.addNgramProb(['c', 'b', 'word'], math.log10(0.3))
        lm.addNgramProb(['c', 'd', 'word'], math.log10(0.1))
        self.assertAlmostEqual(lm.stupidBackoffProb(['word']), math.log10(0.6))
        self.assertAlmostEqual(lm.stupidBackoffProb(['b', 'word']), math.log10(0.5))
        self.assertAlmostEqual(lm.stupidBackoffProb(['a', 'b', 'word']), math.log10(0.2))

    def test_small_and_zero_probabilities(self):
        lm = NgramLM(2)
        lm.addNgramProb(['a', 'x'], float('-inf'))
        lm.addNgramProb(['b', 'x'], float('-inf'))
        self.assertEqual(lm.stupidBackoffProb(['x']), float('-inf'))
        lm.addNgramProb(['c', 'x'], -500.0)
        lm.addNgramProb(['d', 'x'], -500.0)
        self.assertAlmostEqual(lm.stupidBackoffProb(['x']), -500 + math.log10(2))

    def test_addNgramCount(self):
        order = 3
        lm = NgramLM(order)
        li = "who knows who can do that ?".split()
        for i in xrange(len(li) - order + 1):
            lm.addNgramCount(li[i:i+order])
        self.assertEqual(len(lm._root.count), len(li) - order + 1)
        self.assertEqual(len(lm._root.children), len(li) - order + 1)
        for i in xrange(order - 2, len(li) - 1):
            self.assertTrue(lm._root.children.has_key(li[i]))

if __name__ == '__main__':
    unittest.main()
