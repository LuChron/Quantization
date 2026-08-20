class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

    def __repr__(self):
        return f"Node({self.value})"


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
            current = current.next
        return count

    def head(self):
        if self.head is None:
            raise EmptyListException("The list is empty.")
        return self.head.value

    def push(self, value):
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node

    def pop(self):
        if self.head is None:
            raise EmptyListException("The list is empty.")
        popped_value = self.head.value
        self.head = self.head.next
        return popped_value

    def reversed(self):
        reversed_list = LinkedList()
        current = self.head
        while current:
            reversed_list.push(current.value)
            current = current.next
        return reversed_list

    def __iter__(self):
        current = self.head
        while current:
            yield current.value
            current = current.next


class EmptyListException(Exception):
    """Exception raised when the linked list is empty.

    message: explanation of the error.

    """
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)
