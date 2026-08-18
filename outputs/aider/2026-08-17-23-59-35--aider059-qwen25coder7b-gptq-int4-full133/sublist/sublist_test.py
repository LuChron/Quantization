import unittest
from sublist import sublist, Sublist

class TestSublist(unittest.TestCase):

    def test_sublist(self):
        self.assertEqual(sublist([1, 2], [1]), Sublist.SUBLIST)

    def test_superlist(self):
        self.assertEqual(sublist([1], [1, 2]), Sublist.SUPERLIST)

    def test_equal(self):
        self.assertEqual(sublist([1, 2], [1, 2]), Sublist.EQUAL)

    def test_unequal(self):
        self.assertEqual(sublist([1, 2], [2, 1]), Sublist.UNEQUAL)

if __name__ == '__main__':
    unittest.main()
