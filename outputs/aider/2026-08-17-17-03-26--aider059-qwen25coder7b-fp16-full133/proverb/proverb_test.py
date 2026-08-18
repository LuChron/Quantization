import unittest
from proverb import proverb

class ProverbTest(unittest.TestCase):

    def test_zero_pieces(self):
        self.assertEqual(proverb([]), [])

    def test_one_piece(self):
        self.assertEqual(proverb(["nail"]), ["And all for the want of a nail."])

    def test_two_pieces(self):
        self.assertEqual(proverb(["nail", "shoe"], qualifier="horseshoe"), [
            "For want of a nail the shoe was lost.",
            "And all for the want of a horseshoe nail."
        ])

    def test_three_pieces(self):
        self.assertEqual(proverb(["nail", "shoe", "horse"], qualifier="horseshoe"), [
            "For want of a nail the shoe was lost.",
            "For want of a shoe the horse was lost.",
            "And all for the want of a horseshoe nail."
        ])

    def test_four_pieces(self):
        self.assertEqual(proverb(["nail", "shoe", "horse", "rider"], qualifier="horseshoe"), [
            "For want of a nail the shoe was lost.",
            "For want of a shoe the horse was lost.",
            "For want of a horse the rider was lost.",
            "And all for the want of a horseshoe nail."
        ])

    def test_full_proverb(self):
        self.assertEqual(proverb(["nail", "shoe", "horse", "rider", "message", "battle", "kingdom"], qualifier="horseshoe"), [
            "For want of a nail the shoe was lost.",
            "For want of a shoe the horse was lost.",
            "For want of a horse the rider was lost.",
            "For want of a rider the message was lost.",
            "For want of a message the battle was lost.",
            "For want of a battle the kingdom was lost.",
            "And all for the want of a horseshoe nail."
        ])

if __name__ == '__main__':
    unittest.main()
