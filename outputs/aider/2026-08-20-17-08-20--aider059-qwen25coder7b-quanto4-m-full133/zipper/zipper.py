class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

class Zipper:
    @staticmethod
    def from_tree(tree):
        if isinstance(tree, dict):
            return Zipper.from_dict(tree)
        elif isinstance(tree, list):
            return Zipper.from_list(tree)
        else:
            raise ValueError("Unsupported tree type")

    @staticmethod
    def from_dict(tree):
        if 'value' not in tree:
            raise ValueError("Dictionary must contain 'value' key")
        value = tree['value']
        left = tree.get('left', None)
        right = tree.get('right', None)
        return Zipper(Node(value, Zipper.from_tree(left), Zipper.from_tree(right)), None, None)

    @staticmethod
    def from_list(tree):
        if len(tree) != 3:
            raise ValueError("List must contain exactly three elements: [value, left, right]")
        value, left, right = tree
        return Zipper(Node(value, Zipper.from_tree(left), Zipper.from_tree(right)), None, None)

    def __init__(self, tree, parent, direction):
        self.tree = tree
        self.parent = parent
        self.direction = direction

    def to_tree(self):
        if self.parent is None:
            return self.tree.to_dict() if hasattr(self.tree, 'to_dict') else self.tree
        else:
            if self.direction == 'left':
                self.parent.left = self.to_tree()
            elif self.direction == 'right':
                self.parent.right = self.to_tree()
            return self.parent.to_tree()

    def value(self):
        return self.tree.value

    def set_value(self, value):
        return Zipper(Node(value, self.tree.left, self.tree.right), self.parent, self.direction)

    def left(self):
        if self.tree.left is not None:
            return Zipper(self.tree.left, self.tree, 'left')
        return self

    def right(self):
        if self.tree.right is not None:
            return Zipper(self.tree.right, self.tree, 'right')
        return self

    def up(self):
        if self.parent is not None:
            if self.direction == 'left':
                return Zipper(self.parent, self.parent.parent, 'right')
            elif self.direction == 'right':
                return Zipper(self.parent, self.parent.parent, 'left')
        return self
