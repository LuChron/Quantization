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
        if from_node not in self._get_labels():
            raise ValueError(f"Node '{from_node}' not found in the tree.")
        
        # Find the path from the root to 'from_node'
        path = self._find_path(self.label, from_node)
        if not path:
            raise ValueError(f"No path found from root to node '{from_node}'.")
        
        # Reorient the tree from the perspective of 'from_node'
        new_root = self
        for node in reversed(path[:-1]):
            new_root = next(child for child in new_root.children if child.label == node)
        
        return new_root

    def path_to(self, from_node, to_node):
        if from_node not in self._get_labels() or to_node not in self._get_labels():
            raise ValueError(f"One or both of the nodes '{from_node}' and/or '{to_node}' not found in the tree.")
        
        # Find the path from 'from_node' to 'to_node'
        path = self._find_path(from_node, to_node)
        if not path:
            raise ValueError(f"No path found from node '{from_node}' to node '{to_node}'.")
        
        return path

    def _get_labels(self):
        labels = set()
        for child in self.children:
            labels.add(child.label)
            labels.update(child._get_labels())
        return labels

    def _find_path(self, start, end, path=[]):
        path = path + [self.label]
        if self.label == end:
            return path
        for child in self.children:
            new_path = child._find_path(start, end, path)
            if new_path:
                return new_path
        return None
