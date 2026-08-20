class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
    
    def to_dict(self):
        if not self:
            return {}
        return {
            'v': self.val,
            'l': self.left.to_dict() if self.left else {},
            'r': self.right.to_dict() if self.right else {}
        }

def tree_from_traversals(preorder, inorder):
    # Helper function to validate input
    def validate_traversals(p, i):
        if len(p) != len(i):
            raise ValueError("traversals must have the same length")
        if set(p) != set(i):
            raise ValueError("traversals must have the same elements")
        if len(set(p)) != len(p):
            raise ValueError("traversals must contain unique items")

    # Validate the input
    validate_traversals(preorder, inorder)

    # Helper function to build the tree
    def build_tree(preorder, inorder):
        if not preorder or not inorder:
            return None
        
        root_val = preorder.pop(0)
        root = TreeNode(root_val)
        
        root_index = inorder.index(root_val)
        
        root.left = build_tree(preorder, inorder[:root_index])
        root.right = build_tree(preorder, inorder[root_index + 1:])
        
        return root

    # Build the tree
    root = build_tree(preorder, inorder)
    
    # Convert the tree to a dictionary
    return root.to_dict()
