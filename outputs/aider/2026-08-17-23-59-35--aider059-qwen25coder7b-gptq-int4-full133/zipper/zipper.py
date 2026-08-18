class Zipper:
    def __init__(self, tree, focus=None, parent=None, prev=None, next_=None):
        self.tree = tree
        self.focus = focus
        self.parent = parent
        self.prev = prev
        self.next_ = next_

    @staticmethod
    def from_tree(tree):
        return Zipper(tree)

    def value(self):
        return self.focus.value if self.focus else None

    def set_value(self, value):
        if self.focus:
            self.focus.value = value
        return self

    def left(self):
        if self.focus and self.focus.left:
            return Zipper(
                self.tree,
                self.focus.left,
                self,
                self.prev,
                self.next_
            )
        return self

    def set_left(self, tree):
        if self.focus:
            self.focus.left = tree
            if tree:
                tree.parent = self.focus
        return self

    def right(self):
        if self.focus and self.focus.right:
            return Zipper(
                self.tree,
                self.focus.right,
                self,
                self.prev,
                self.next_
            )
        return self

    def set_right(self, tree):
        if self.focus:
            self.focus.right = tree
            if tree:
                tree.parent = self.focus
        return self

    def up(self):
        if self.parent:
            return Zipper(
                self.tree,
                self.parent.focus,
                self.parent.parent,
                self.parent.prev,
                self.parent.next_
            )
        return self

    def to_tree(self):
        return self.tree

    def insert_before(self, tree):
        if self.parent:
            if self.prev:
                self.prev.set_next(tree)
            else:
                self.parent.set_left(tree)
            tree.set_prev(self.prev)
            tree.set_next(self)
            self.set_prev(tree)
        return self

    def insert_after(self, tree):
        if self.parent:
            if self.next_:
                self.next_.set_prev(tree)
            else:
                self.parent.set_right(tree)
            tree.set_prev(self)
            tree.set_next(self.next_)
            self.set_next(tree)
        return self

    def delete(self):
        if self.parent:
            if self.prev:
                self.prev.set_next(self.next_)
            else:
                self.parent.set_left(self.next_)
            if self.next_:
                self.next_.set_prev(self.prev_)
            else:
                self.parent.set_right(self.prev_)
        return self.up()
