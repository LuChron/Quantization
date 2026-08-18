class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def tree_to_dict(node):
    if node is None:
        return {}
    return {
        'v': node.val,
        'l': tree_to_dict(node.left),
        'r': tree_to_dict(node.right)
    }

def tree_from_traversals(preorder, inorder):
    # Validate input lengths
    if len(preorder) != len(inorder):
        raise ValueError("traversals must have the same length")
    
    # Validate input elements
    if set(preorder) != set(inorder):
        raise ValueError("traversals must have the same elements")
    
    # Validate uniqueness of elements
    if len(set(preorder)) != len(preorder):
        raise ValueError("traversals must contain unique items")
    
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
    
    root = build_tree(preorder, inorder)
    return tree_to_dict(root)

# Example usage:
# preorder = ['a', 'i', 'x', 'f', 'r']
# inorder = ['i', 'a', 'f', 'x', 'r']
# root = tree_from_traversals(preorder, inorder)
