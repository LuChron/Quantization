from json import dumps


class Tree:
    def __init__(self, label, children=None):
        self.label = label
        self.children = children if children is not None else []
        self.parent = None

    def __dict__(self):
        return {self.label: [c.__dict__() for c in sorted(self.children)]}

    def __str__(self, indent=None):
        return dumps(self.__dict__(), indent=indent)

    def __lt__(self, other):
        return self.label < other.label

    def __eq__(self, other):
        return self.__dict__() == other.__dict__()

    def reparent(self, from_node):
        if from_node not in self._get_all_nodes():
            raise ValueError(f"Node {from_node} not found in the tree")
        
        # Create a new tree with the from_node as the root
        new_root = self._find_node(from_node)
        new_tree = Tree(new_root.label, new_root.children)
        
        # Remove the from_node from its original parent
        parent = new_root.parent
        if parent:
            parent.children.remove(new_root)
        
        # Set the from_node as the root of the new tree
        new_tree.parent = None
        
        return new_tree

    def path_to(self, start_node, end_node):
        if start_node not in self._get_all_nodes() or end_node not in self._get_all_nodes():
            raise ValueError(f"One or both of the nodes {start_node} and {end_node} not found in the tree")
        
        start_node_obj = self._find_node(start_node)
        end_node_obj = self._find_node(end_node)
        
        # Find the lowest common ancestor (LCA) of start_node and end_node
        lca = self._find_lca(start_node_obj, end_node_obj)
        
        # Get the path from LCA to start_node
        path_to_start = self._get_path(lca, start_node_obj)
        # Get the path from LCA to end_node
        path_to_end = self._get_path(lca, end_node_obj)
        
        # Combine the paths
        path = path_to_start[:-1] + path_to_end[::-1]
        
        return path

    def _get_all_nodes(self):
        nodes = set()
        for node in self._yield_all_nodes():
            nodes.add(node.label)
        return nodes

    def _yield_all_nodes(self):
        yield self
        for child in self.children:
            yield from child._yield_all_nodes()

    def _find_node(self, label):
        for node in self._yield_all_nodes():
            if node.label == label:
                return node
        raise ValueError(f"Node {label} not found in the tree")

    def _find_lca(self, node1, node2):
        ancestors1 = set()
        current = node1
        while current:
            ancestors1.add(current)
            current = current.parent
        
        current = node2
        while current:
            if current in ancestors1:
                return current
            current = current.parent
        
        raise ValueError("No common ancestor found")

    def _get_path(self, start, end):
        path = []
        current = end
        while current != start:
            path.append(current.label)
            current = current.parent
        path.append(start.label)
        return path

    @property
    def parent(self):
        return self._parent

    @parent.setter
    def parent(self, value):
        self._parent = value
