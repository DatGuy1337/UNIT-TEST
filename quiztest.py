import unittest
from quiz import calculate_total, calculate_average, find_highest, find_lowest

class TestQuizScorer(unittest.TestCase):

    def test_total(self):
        self.assertEqual(calculate_total([50, 70, 20, 8, 2]), 150)
        self.assertEqual(calculate_total([]), 0)

    def test_average(self):
        self.assertEqual(calculate_average([50, 70, 20, 8, 2]), 30)
        self.assertEqual(calculate_average([]), 0)

    def test_highest(self):
        self.assertEqual(find_highest([50, 70, 20, 8, 2]), 70)
        self.assertIsNone(find_highest([]))

    def test_lowest(self):
        self.assertEqual(find_lowest([50, 70, 20, 8, 2]), 2)
        self.assertIsNone(find_lowest([]))
        

if __name__ == "__main__":
    unittest.main()