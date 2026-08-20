import unittest
from simple_linked_list import LinkedList, Node, EmptyListException

class SimpleLinkedListTest(unittest.TestCase):

    def test_error_on_empty_list_head(self):
        sut = LinkedList()
        with self.assertRaises(EmptyListException) as context:
            sut.head
        self.assertIn('The list is empty.', str(context.exception))

    def test_non_empty_list_has_correct_head(self):
        sut = LinkedList([2, 1])
        self.assertEqual(sut.head.value, 2)

    def test_non_empty_list_traverse(self):
        sut = LinkedList([1, 2, 3])
        result = []
        for value in sut:
            result.append(value)
        self.assertEqual(result, [1, 2, 3])

    def test_pop_from_singleton_list_removes_head(self):
        sut = LinkedList([5])
        sut.pop()
        self.assertIsNone(sut.head)

    def test_pushing_to_empty_list_changes_head(self):
        sut = LinkedList()
        sut.push(5)
        self.assertEqual(sut.head.value, 5)

    def test_singleton_list_has_head(self):
        sut = LinkedList([1])
        self.assertEqual(sut.head.value, 1)


if __name__ == '__main__':
    unittest.main()
