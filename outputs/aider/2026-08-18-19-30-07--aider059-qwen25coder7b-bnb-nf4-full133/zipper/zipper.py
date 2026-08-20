class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

class Zipper:
    @staticmethod
    def from_tree(tree):
        if isinstance(tree, dict):
            return Zipper.from_dict(tree), None
        elif isinstance(tree, Node):
            return Zipper(tree, None, None, tree), None
        else:
            raise ValueError("Invalid input type")

    @staticmethod
    def from_dict(tree_dict):
        if 'value' not in tree_dict:
            raise ValueError("Dictionary must contain a 'value' key")
        value = tree_dict['value']
        left = tree_dict.get('left')
        right = tree_dict.get('right')
        return Node(value, Zipper.from_dict(left) if left else None, Zipper.from_dict(right) if right else None)

    def __init__(self, node, prev, parent, tree):
        self.node = node
        self.prev = prev
        self.parent = parent
        self.tree = tree

    def value(self):
        return self.node.value

    def set_value(self, value):
        return Zipper(Node(value, self.node.left, self.node.right), self.prev, self.parent, self.tree)

    def left(self):
        if self.node.left:
            return Zipper(self.node.left, self.node, self, self.tree)
        return None, None

    def right(self):
        if self.node.right:
            return Zipper(self.node.right, self.node, self, self.tree)
        return None, None

    def up(self):
        if self.parent:
            if self.prev == self.parent.left:
                return Zipper(self.parent, self.parent.right, self.parent.parent, self.tree)
            else:
                return Zipper(self.parent, self.parent.left, self.parent.parent, self.tree)
        return None, None

    def to_tree(self):
        return self.tree
