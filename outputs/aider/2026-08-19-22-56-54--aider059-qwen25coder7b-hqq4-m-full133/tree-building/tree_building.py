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

    # Check for broken tree
    ordered_ids = [record.record_id for record in records]
    if ordered_ids[-1] != len(ordered_ids) - 1:
        raise ValueError("Record id is invalid or out of order.")
    if ordered_ids[0] != 0:
        raise ValueError("Record id is invalid or out of order.")

    # Create a dictionary to map record_id to Node
    node_map = {record.record_id: Node(record.record_id) for record in records}

    # Build the tree
    root = None
    for record in records:
        if record.record_id == 0:
            if record.parent_id != 0:
                raise ValueError("Root record must have parent ID equal to itself")
            root = node_map[record.record_id]
        else:
            if record.record_id <= record.parent_id:
                raise ValueError("Node parent_id should be smaller than it's record_id.")
            if record.record_id == record.parent_id:
                raise ValueError("Only root should have equal record and parent id.")
            parent_node = node_map.get(record.parent_id)
            if parent_node is None:
                raise ValueError(f"Parent record ID {record.parent_id} does not exist")
            parent_node.children.append(node_map[record.record_id])  # Corrected here

    return root
