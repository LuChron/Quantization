from json import dumps


class Tree:
    def __init__(self, label, children=None):
        self.label = label
        self.children = children if children is not None else []

    def __dict__(self):
        return {self.label: [c.__dict__() for c in sorted(self.children)]}

    def __str__(self, indent=None):
        return dumps(self.__dict__(), indent=indent)

    def __lt__(self, other):
        return self.label < other.label

    def __eq__(self, other):
        return self.__dict__() == other.__dict__()

    def from_pov(self, from_node):
        if from_node not in self.get_all_nodes():
            raise ValueError(f"Node '{from_node}' not found in the tree.")
        
        # Create a new tree starting from the 'from_node'
        new_root = self.find_node(from_node)
        new_tree = Tree(new_root.label)
        self._reparent(new_root, new_tree)
        return new_tree

    def path_to(self, start_node, end_node):
        if start_node not in self.get_all_nodes() or end_node not in self.get_all_nodes():
            raise ValueError(f"One or both of the nodes '{start_node}' and '{end_node}' not found in the tree.")
        
        path = []
        self._find_path(self.find_node(start_node), end_node, path)
        if not path:
            raise ValueError(f"No path found from '{start_node}' to '{end_node}'.")
        
        return path

    def _reparent(self, current, parent):
        parent.children = [Tree(child.label) for child in current.children]
        for child in parent.children:
            self._reparent(current.find_node(child.label), child)

    def _find_path(self, current, target, path):
        if isinstance(current, str):
            current = self.find_node(current)
        
        if current.label == target:
            path.append(current.label)
            return True
        
        for child in current.children:
            if self._find_path(child, target, path):
                path.insert(0, current.label)
                return True
        
        return False

    def get_all_nodes(self):
        nodes = set()
        self._get_all_nodes(self, nodes)
        return nodes

    def _get_all_nodes(self, node, nodes):
        nodes.add(node.label)
        for child in node.children:
            self._get_all_nodes(child, nodes)

    def find_node(self, label):
        if self.label == label:
            return self
        for child in self.children:
            result = child.find_node(label)
            if result:
                return result
        return None
