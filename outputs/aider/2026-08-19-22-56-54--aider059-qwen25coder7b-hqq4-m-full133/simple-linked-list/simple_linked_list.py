class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

    def get_value(self):
        return self.value

    def get_next(self):
        return self.next


class LinkedList:
    def __init__(self, values=[]):
        self.head = None
        for value in values:
            self.push(value)

    def __len__(self):
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.get_next()
        return count

    def get_head(self):
        if self.head is None:
            raise EmptyListException("The list is empty.")
        return self.head.get_value()

    def push(self, value):
        new_node = Node(value)
        new_node.set_next(self.head)
        self.head = new_node

    def pop(self):
        if self.head is None:
            raise EmptyListException("The list is empty.")
        popped_value = self.head.get_value()
        self.head = self.head.get_next()
        return popped_value

    def reversed(self):
        prev = None
        current = self.head
        while current:
            next_node = current.get_next()
            current.set_next(prev)
            prev = current
            current = next_node
        self.head = prev

    def __iter__(self):
        current = self.head
        while current:
            yield current.get_value()
            current = current.get_next()


class EmptyListException(Exception):
    """Exception raised when the linked list is empty.

    message: explanation of the error.

    """
    def __init__(self, message):
        self.message = message
