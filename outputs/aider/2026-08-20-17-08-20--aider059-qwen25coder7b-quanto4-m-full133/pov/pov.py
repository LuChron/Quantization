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
        if from_node not in self._find_labels():
            raise ValueError(f"Node '{from_node}' not found in the tree.")
        
        # Find the path from the root to the from_node
        path = []
        current = self
        while current.label != from_node:
            path.append(current.label)
            current = next((child for child in current.children if child.label in path), None)
            if current is None:
                raise ValueError(f"Node '{from_node}' not found in the tree.")
        
        # Reparent the tree from the perspective of from_node
        new_root = self._reparent_from_path(path)
        return new_root

    def _find_labels(self):
        labels = set()
        for child in self.children:
            labels.add(child.label)
            labels.update(child._find_labels())
        return labels

    def _reparent_from_path(self, path):
        if len(path) == 1:
            return self
        
        current = self
        for label in path[:-1]:
            current = next(child for child in current.children if child.label == label)
        
        new_root = next(child for child in current.children if child.label == path[-1])
        current.children.remove(new_root)
        new_root.children.extend(self.children)
        return new_root

    def path_to(self, from_node, to_node):
        if from_node not in self._find_labels() or to_node not in self._find_labels():
            raise ValueError(f"One or both of the nodes '{from_node}' and/or '{to_node}' not found in the tree.")
        
        # Find the path from from_node to to_node
        stack = [(self, [])]
        visited = set()
        
        while stack:
            current, path = stack.pop()
            if current.label == from_node:
                start_index = len(path)
            
            if current.label == to_node:
                end_index = len(path)
                return path[start_index:]
            
            visited.add(current.label)
            for child in current.children:
                if child.label not in visited:
                    stack.append((child, path + [current.label]))
        
        raise ValueError(f"No path found from '{from_node}' to '{to_node}'.")
