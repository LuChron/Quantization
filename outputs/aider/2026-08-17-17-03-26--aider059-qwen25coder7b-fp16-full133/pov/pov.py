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
        
        # Reorient the tree from the perspective of from_node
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
        self._collect_nodes(nodes)
        return nodes

    def _collect_nodes(self, nodes):
        nodes.add(self.label)
        for child in self.children:
            child._collect_nodes(nodes)

    def _find_path(self, start, end, path=[]):
        path = path + [self.label]
        if self.label == end:
            return path
        for child in self.children:
            newpath = child._find_path(start, end, path)
            if newpath:
                return newpath
        return None

    def _reorient_tree(self, path):
        if len(path) <= 1:
            return self
        
        current_node = self
        for i in range(1, len(path)):
            parent_label = path[i - 1]
            child_label = path[i]
            
            # Find the parent node
            parent_node = next((child for child in current_node.children if child.label == parent_label), None)
            if not parent_node:
                raise ValueError(f"Parent node '{parent_label}' not found during reorientation.")
            
            # Remove the current node from the parent's children list
            parent_node.children.remove(current_node)
            
            # Add the current node as a child of the parent's parent
            grand_parent_label = path[i - 2] if i > 1 else None
            grand_parent_node = parent_node.parent if hasattr(parent_node, 'parent') else None
            
            if grand_parent_node:
                grand_parent_node.children.append(current_node)
                current_node.parent = grand_parent_node
            else:
                current_node.parent = None
        
        return current_node
