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
        for value in reversed(values):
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

    def traverse(self):
        current = self.head
        values = []
        while current:
            values.append(current.get_value())
            current = current.get_next()
        return values

    def __iter__(self):
        current = self.head
        while current:
            yield current.get_value()
            current = current.get_next()


class EmptyListException(Exception):
    pass
