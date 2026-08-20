import unittest
from proverb import proverb

class ProverbTest(unittest.TestCase):

    def test_zero_pieces(self):
        self.assertEqual(proverb([]), '')

    def test_two_pieces(self):
        self.assertEqual(proverb(['nail', 'shoe']), 
                         'For want of a nail the shoe was lost.\n'
                         'And all for the want of a nail.')

    def test_three_pieces(self):
        self.assertEqual(proverb(['nail', 'shoe', 'horse']),
                         'For want of a nail the shoe was lost.\n'
                         'For want of a shoe the horse was lost.\n'
                         'And all for the want of a nail.')

    def test_four_pieces(self):
        self.assertEqual(proverb(['nail', 'shoe', 'horse', 'rider']),
                         'For want of a nail the shoe was lost.\n'
                         'For want of a shoe the horse was lost.\n'
                         'For want of a horse the rider was lost.\n'
                         'And all for the want of a nail.')

    def test_full_proverb(self):
        self.assertEqual(proverb(['nail', 'shoe', 'horse', 'rider', 'message', 'battle', 'kingdom']),
                         'For want of a nail the shoe was lost.\n'
                         'For want of a shoe the horse was lost.\n'
                         'For want of a horse the rider was lost.\n'
                         'For want of a rider the message was lost.\n'
                         'For want of a message the battle was lost.\n'
                         'For want of a battle the kingdom was lost.\n'
                         'And all for the want of a nail.')

    def test_an_optional_qualifier_in_the_final_consequences(self):
        self.assertEqual(proverb(['nail', 'shoe', 'horse', 'rider', 'message', 'battle', 'kingdom'], qualifier='horseshoe'),
                         'For want of a nail the shoe was lost.\n'
                         'For want of a shoe the horse was lost.\n'
                         'For want of a horse the rider was lost.\n'
                         'For want of a rider the message was lost.\n'
                         'For want of a message the battle was lost.\n'
                         'For want of a battle the kingdom was lost.\n'
                         'And all for the want of a horseshoe nail.')
