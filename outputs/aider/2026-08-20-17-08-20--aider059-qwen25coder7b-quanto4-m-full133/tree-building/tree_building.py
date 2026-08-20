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
    if records[-1].record_id != len(records) - 1:
        raise ValueError("Record id is invalid or out of order.")
    if records[0].record_id != 0:
        raise ValueError("Record id is invalid or out of order.")

    # Dictionary to hold nodes for quick lookup
    node_map = {}

    # Create nodes and add them to the map
    for record in records:
        node = Node(record.record_id)
        node_map[record.record_id] = node

    # Link nodes based on parent_id
    for record in records:
        if record.record_id == 0:
            if record.parent_id != 0:
                raise ValueError("Root node must have parent ID equal to its own ID")
        elif record.record_id <= record.parent_id:
            raise ValueError("Node parent_id should be smaller than it's record_id.")
        else:
            parent_node = node_map.get(record.parent_id)
            if parent_node is None:
                raise ValueError(f"Parent node with ID {record.parent_id} does not exist")
            parent_node.children.append(node_map[record.record_id])

    # Return the root node
    return node_map[0]
