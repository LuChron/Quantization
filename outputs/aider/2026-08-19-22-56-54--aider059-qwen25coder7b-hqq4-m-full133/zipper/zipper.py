class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

class Zipper:
    @staticmethod
    def from_tree(tree):
        if isinstance(tree, dict):
            # Convert dictionary to Node object
            tree = Node(tree['value'], tree.get('left'), tree.get('right'))
        return Zipper(tree, None, None)

    def __init__(self, tree, parent, direction):
        self.tree = tree
        self.parent = parent
        self.direction = direction

    def value(self):
        return self.tree.value

    def set_value(self, value):
        return Zipper(Node(value, self.tree.left, self.tree.right), self.parent, self.direction)

    def left(self):
        if self.tree.left:
            return Zipper(self.tree.left, self, 'left')
        else:
            return self

    def right(self):
        if self.tree.right:
            return Zipper(self.tree.right, self, 'right')
        else:
            return self

    def up(self):
        if self.parent:
            if self.direction == 'left':
                return self.parent.left()
            elif self.direction == 'right':
                return self.parent.right()
        return self

    def to_tree(self):
        if self.parent:
            if self.direction == 'left':
                return self.parent.set_left(self.to_tree())
            elif self.direction == 'right':
                return self.parent.set_right(self.to_tree())
        return self.tree

    def insert_before(self, tree):
        if self.parent:
            if self.direction == 'left':
                return self.parent.set_left(Zipper.from_tree(tree).to_tree())
            elif self.direction == 'right':
                return self.parent.set_left(Zipper.from_tree(tree).to_tree().right())
        return Zipper.from_tree(tree)

    def insert_after(self, tree):
        if self.parent:
            if self.direction == 'left':
                return self.parent.set_right(Zipper.from_tree(tree).to_tree().left())
            elif self.direction == 'right':
                return self.parent.set_right(Zipper.from_tree(tree).to_tree())
        return Zipper.from_tree(tree)

    def delete(self):
        if self.parent:
            if self.direction == 'left':
                return self.parent.set_left(None)
            elif self.direction == 'right':
                return self.parent.set_right(None)
        return Zipper.from_tree(None)
