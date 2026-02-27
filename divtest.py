import unittest
import div
class TestDivision(unittest.TestCase):
    def test_division(self):
        self.assertEqual(div.divison(10, 2), 5)
        self.assertEqual(div.divison(20, 4), 5)
        self.assertEqual(div.divison(15, 3), 5)

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            div.divison(10, 0)

if __name__ == '__main__':
    unittest.main()