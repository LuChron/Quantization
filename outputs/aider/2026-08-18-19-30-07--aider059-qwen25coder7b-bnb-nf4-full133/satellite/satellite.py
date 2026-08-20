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
    if len(preorder) != len(inorder):
        raise ValueError("traversals must have the same length")
    
    if set(preorder) != set(inorder):
        raise ValueError("traversals must have the same elements")
    
    if len(set(preorder)) != len(preorder):
        raise ValueError("traversals must contain unique items")
    
    if not preorder:
        return None
    
    root_val = preorder[0]
    root_index = inorder.index(root_val)
    
    root = TreeNode(root_val)
    root.left = tree_from_traversals(preorder[1:root_index + 1], inorder[:root_index])
    root.right = tree_from_traversals(preorder[root_index + 1:], inorder[root_index + 1:])
    
    return tree_to_dict(root)
