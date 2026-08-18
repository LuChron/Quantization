class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

class Zipper:
    @staticmethod
    def from_tree(tree):
        if not isinstance(tree, TreeNode):
            raise ValueError("Input must be a TreeNode")
        return Zipper(tree, None, None, None)

    def __init__(self, tree, parent, left_sibling, right_sibling):
        self.tree = tree
        self.parent = parent
        self.left_sibling = left_sibling
        self.right_sibling = right_sibling

    def value(self):
        return self.tree.value

    def set_value(self, value):
        new_tree = TreeNode(value, self.tree.left, self.tree.right)
        return Zipper(new_tree, self.parent, self.left_sibling, self.right_sibling)

    def left(self):
        if self.tree.left:
            return Zipper(self.tree.left, self, None, self.tree.right)
        return self

    def right(self):
        if self.tree.right:
            return Zipper(self.tree.right, self, self.tree.left, None)
        return self

    def up(self):
        return self.parent

    def to_tree(self):
        if self.parent:
            if self.left_sibling:
                self.left_sibling.right = self.tree
            else:
                self.parent.left = self.tree
            if self.right_sibling:
                self.right_sibling.left = self.tree
            else:
                self.parent.right = self.tree
            return self.parent.to_tree()
        return self.tree

    def insert_before(self, tree):
        new_node = TreeNode(None, tree, self.tree)
        if self.left_sibling:
            self.left_sibling.right = new_node
        else:
            self.parent.left = new_node
        new_node.right = self.tree
        return Zipper(new_node, self.parent, self.left_sibling, self)

    def insert_after(self, tree):
        new_node = TreeNode(None, self.tree, tree)
        if self.right_sibling:
            self.right_sibling.left = new_node
        else:
            self.parent.right = new_node
        new_node.left = self.tree
        return Zipper(new_node, self.parent, self, self.right_sibling)

    def delete(self):
        if self.left_sibling:
            self.left_sibling.right = self.right_sibling
        elif self.parent:
            self.parent.left = self.right_sibling
        if self.right_sibling:
            self.right_sibling.left = self.left_sibling
        elif self.parent:
            self.parent.right = self.left_sibling
        if self.parent:
            return self.parent.up()
        return Zipper(None, None, None, None)
