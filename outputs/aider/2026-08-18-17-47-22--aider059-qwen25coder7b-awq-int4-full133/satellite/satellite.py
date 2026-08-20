class TreeNode:
    def __init__(self, value=0, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

def tree_to_dict(node):
    if node is None:
        return {}
    return {
        'v': node.value,
        'l': tree_to_dict(node.left),
        'r': tree_to_dict(node.right)
    }

def tree_from_traversals(preorder, inorder):
    # Validate the input parameters
    if len(preorder) != len(inorder):
        raise ValueError("traversals must have the same length")
    
    if set(preorder) != set(inorder):
        raise ValueError("traversals must have the same elements")
    
    if len(set(preorder)) != len(preorder):
        raise ValueError("traversals must contain unique items")
    
    # Base case: if the traversals are empty, return None
    if not preorder:
        return None
    
    # The first element of preorder is the root
    root_value = preorder[0]
    root = TreeNode(root_value)
    
    # Find the index of the root in inorder traversal
    root_index = inorder.index(root_value)
    
    # Left subtree: preorder[1:root_index+1], inorder[:root_index]
    root.left = tree_from_traversals(preorder[1:root_index+1], inorder[:root_index])
    
    # Right subtree: preorder[root_index+1:], inorder[root_index+1:]
    root.right = tree_from_traversals(preorder[root_index+1:], inorder[root_index+1:])
    
    return tree_to_dict(root)
