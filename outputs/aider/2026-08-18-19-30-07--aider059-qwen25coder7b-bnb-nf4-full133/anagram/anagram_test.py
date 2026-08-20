import unittest
from anagram import find_anagrams

class AnagramTest(unittest.TestCase):

    def test_no_matches(self):
        self.assertEqual(find_anagrams('diaper', ['hello', 'world']), [])

    def test_detect_simple_anagram(self):
        self.assertEqual(find_anagrams('listen', ['enlist', 'google', 'inlets', 'banana']), ['enlist', 'inlets'])

    def test_detect_partial_anagram(self):
        self.assertEqual(find_anagrams('partial', ['stapler', 'realist', 'parlour']), ['stapler', 'realist'])

    def test_detect_identical_words_in_list(self):
        self.assertEqual(find_anagrams('corn', ['cron', 'crony', 'rocker']), ['cron', 'crony'])

    def test_detect_anagrams_with_mixed_case(self):
        self.assertEqual(find_anagrams('Listen', ['enlist', 'google', 'Inlets', 'banana']), ['enlist', 'Inlets'])

    def test_handles_case_of_greek_letters(self):
        self.assertCountEqual(find_anagrams("ΑΒΓ", ["αβγ"]), ["αβγ"])

    def test_words_are_not_anagrams_of_themselves_even_if_letter_case_is_completely_different(self):
        self.assertCountEqual(find_anagrams("BANANA", ["banana"]), [])

    def test_words_are_not_anagrams_of_themselves_even_if_letter_case_is_partially_different(self):
        self.assertCountEqual(find_anagrams("BANANA", ["Banana"]), [])

if __name__ == '__main__':
    unittest.main()
