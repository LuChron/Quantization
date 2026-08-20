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

    # Check if the last record_id matches the length of the list minus one
    if records[-1].record_id != len(records) - 1:
        raise ValueError('Record id is invalid or out of order.')

    # Check if the first record_id is 0
    if records[0].record_id != 0:
        raise ValueError('Record id is invalid or out of order.')

    # Create a dictionary to map record_id to Node
    node_map = {}

    # Initialize the root node
    root = None

    for record in records:
        node = Node(record.record_id)
        node_map[record.record_id] = node

        if record.record_id == 0:
            root = node
        else:
            parent_node = node_map.get(record.parent_id)
            if parent_node is None:
                raise ValueError('Node parent_id should be smaller than its record_id.')
            parent_node.children.append(node)

    # Check for cycles
    visited = set()
    stack = [root]

    while stack:
        current = stack.pop()
        if current in visited:
            raise ValueError('Cycle detected in the tree.')
        visited.add(current)
        stack.extend(current.children)

    return root
