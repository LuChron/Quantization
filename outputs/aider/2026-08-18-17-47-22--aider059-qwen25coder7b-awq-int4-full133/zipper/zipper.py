class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

class Zipper:
    @staticmethod
    def from_tree(tree):
        if not isinstance(tree, Node) and tree is not None:
            raise ValueError("Tree must be a Node object or None")
        return Zipper(tree, None, None, None)

    def __init__(self, tree, parent, left_sibling, right_sibling):
        self.tree = tree
        self.parent = parent
        self.left_sibling = left_sibling
        self.right_sibling = right_sibling

    def value(self):
        if self.tree:
            return self.tree.value
        else:
            raise ValueError("Cannot get value of a dead end")

    def set_value(self, value):
        if self.tree:
            new_tree = Node(value, self.tree.left, self.tree.right)
            return Zipper(new_tree, self.parent, self.left_sibling, self.right_sibling)
        else:
            raise ValueError("Cannot set value of a dead end")

    def left(self):
        if self.tree and self.tree.left:
            return Zipper(self.tree.left, self, None, self.tree.right)
        else:
            return None

    def right(self):
        if self.tree and self.tree.right:
            return Zipper(self.tree.right, self, self.tree.left, None)
        else:
            return None

    def up(self):
        if self.parent:
            if self.parent.left == self.tree:
                return Zipper(self.parent, self.parent.parent, self.parent.right, None)
            elif self.parent.right == self.tree:
                return Zipper(self.parent, self.parent.parent, None, self.parent.left)
        return None

    def to_tree(self):
        if self.tree:
            return self.tree
        else:
            raise ValueError("Cannot convert a dead end to a tree")

    def insert_before(self, subtree):
        if self.tree:
            new_parent = Node(None, subtree, self.tree)
            return Zipper(new_parent, self.parent, self.left_sibling, self.right_sibling)
        else:
            raise ValueError("Cannot insert before a dead end")

    def insert_after(self, subtree):
        if self.tree:
            new_parent = Node(None, self.tree, subtree)
            return Zipper(new_parent, self.parent, self.left_sibling, self.right_sibling)
        else:
            raise ValueError("Cannot insert after a dead end")

    def delete(self):
        if self.parent:
            if self.parent.left == self.tree:
                new_parent = self.parent.right
            elif self.parent.right == self.tree:
                new_parent = self.parent.left
            return Zipper(new_parent, self.parent.parent, self.parent.left, self.parent.right)
        else:
            return None
