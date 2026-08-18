class Node:
    def __init__(self, value):
        self._value = value
        self._next = None

    def value(self):
        return self._value

    def next(self):
        return self._next


class LinkedList:
    def __init__(self, values=[]):
        self._head = None
        for value in reversed(values):
            self.push(value)

    def __len__(self):
        count = 0
        current = self._head
        while current:
            count += 1
            current = current.next()
        return count

    def head(self):
        if self._head is None:
            raise EmptyListException("The list is empty.")
        return self._head

    def push(self, value):
        new_node = Node(value)
        new_node._next = self._head
        self._head = new_node

    def pop(self):
        if self._head is None:
            raise EmptyListException("The list is empty.")
        value = self._head.value()
        self._head = self._head.next()
        return value

    def reversed(self):
        reversed_list = []
        current = self._head
        while current:
            reversed_list.append(current.value())
            current = current.next()
        return reversed_list

    def __iter__(self):
        current = self._head
        while current:
            yield current
            current = current.next()


class EmptyListException(Exception):
    pass
