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
        if from_node not in self._get_all_nodes():
            raise ValueError(f"Node '{from_node}' not found in the tree.")
        
        # Find the path from the root to the from_node
        path = self._find_path(self.label, from_node)
        if not path:
            raise ValueError(f"No path found from root to node '{from_node}'.")
        
        # Reorient the tree
        new_root = self._reorient_tree(path)
        return new_root

    def path_to(self, from_node, to_node):
        if from_node not in self._get_all_nodes() or to_node not in self._get_all_nodes():
            raise ValueError(f"One or both of the nodes '{from_node}' and/or '{to_node}' not found in the tree.")
        
        # Find the path from from_node to to_node
        path = self._find_path(from_node, to_node)
        if not path:
            raise ValueError(f"No path found from node '{from_node}' to node '{to_node}'.")
        
        return path

    def _get_all_nodes(self):
        nodes = set()
        self._collect_nodes(self, nodes)
        return nodes

    def _collect_nodes(self, node, nodes):
        nodes.add(node.label)
        for child in node.children:
            self._collect_nodes(child, nodes)

    def _find_path(self, start, end, path=[]):
        path = path + [start]
        if start == end:
            return path
        for node in self.children:
            if node.label not in path:
                newpath = node._find_path(start, end, path)
                if newpath:
                    return newpath
        return None

    def _reorient_tree(self, path):
        if len(path) <= 1:
            return self
        
        current_node = self
        for node_label in path[:-1]:
            found = False
            for child in current_node.children:
                if child.label == node_label:
                    current_node = child
                    found = True
                    break
            if not found:
                raise ValueError(f"Failed to reorient tree correctly.")
        
        # Create a new tree with the last node as the root
        new_root = Tree(path[-1], [])
        current_node = self
        for node_label in reversed(path[:-1]):
            found = False
            for child in current_node.children:
                if child.label == node_label:
                    new_child = Tree(child.label, child.children)
                    new_root.children.append(new_child)
                    current_node = child
                    found = True
                    break
            if not found:
                raise ValueError(f"Failed to reorient tree correctly.")
        
        return new_root
