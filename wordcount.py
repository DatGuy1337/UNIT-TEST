import unittest
import count
class CountTesting(unittest.TestCase):
    def test_count(self):
        r1 = count.count("Hello world")
        self.assertEqual(r1, 2)
    
    def test(self):
        r2 = count.count("A sample text for testing")
        self.assertNotEqual(r2, 3)
    
    def test_True(self):
        r3 = count.count("Hello world")
        self.assertTrue(r3 == 2)
    def test_false(self):
        r4 = count.count("Hello world")
        self.assertFalse(r4 == 0)
if __name__ == '__main__':
    unittest.main()