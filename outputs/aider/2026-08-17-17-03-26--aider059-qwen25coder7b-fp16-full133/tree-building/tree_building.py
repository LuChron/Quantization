class Record:
    def __init__(self, record_id, parent_id):
        self.record_id = record_id
        self.parent_id = parent_id


class Node:
    def __init__(self, node_id):
        self.node_id = node_id
        self.children = []


def BuildTree(records):
    if not records:
        return None

    # Sort records by record_id to ensure correct order
    records.sort(key=lambda x: x.record_id)

    # Check for valid tree structure
    ordered_ids = [record.record_id for record in records]
    if ordered_ids[-1] != len(ordered_ids) - 1:
        raise ValueError("Record id is invalid or out of order.")
    if ordered_ids[0] != 0:
        raise ValueError("Record id is invalid or out of order.")

    # Create nodes dictionary for quick lookup
    nodes = {record.record_id: Node(record.record_id) for record in records}

    # Build the tree
    root = None
    for record in records:
        node = nodes[record.record_id]
        if record.record_id == 0:
            if record.parent_id != 0:
                raise ValueError("Root node must have parent ID equal to its own ID")
            root = node
        else:
            parent_node = nodes.get(record.parent_id)
            if not parent_node:
                raise ValueError(f"Parent node with ID {record.parent_id} does not exist")
            parent_node.children.append(node)

    # Detect cycles
    visited = set()
    def dfs(node, path):
        if node in path:
            raise ValueError("Cycle detected in the tree")
        path.add(node)
        for child in node.children:
            dfs(child, path)
        path.remove(node)

    if root:
        dfs(root, set())

    return root
