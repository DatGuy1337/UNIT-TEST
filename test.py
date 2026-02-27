import unittest
import cal

class test_cal(unittest.TestCase):
    def test_add(self):
        result1 = cal.add(1,2)
        self.assertEqual(result1,3)
        result2 = cal.add(-1,2)
        self.assertEqual(result2,1)
        result3 = cal.add(-1,-2)
        self.assertEqual(result3,-3)

if __name__ == '__main__':
    unittest.main()