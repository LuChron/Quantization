NODE, EDGE, ATTR = range(3)

class Node:
    def __init__(self, name, attrs):
        self.name = name
        self.attrs = attrs

    def __eq__(self, other):
        return self.name == other.name and self.attrs == other.attrs


class Edge:
    def __init__(self, src, dst, attrs):
        self.src = src
        self.dst = dst
        self.attrs = attrs

    def __eq__(self, other):
        return (self.src == other.src and
                self.dst == other.dst and
                self.attrs == other.attrs)


class Graph:
    def __init__(self, data=None):
        if data is None:
            data = []
        
        self.nodes = {}
        self.edges = []
        self.attrs = {}

        for item in data:
            if len(item) != 3:
                raise TypeError("Graph data malformed")
            
            item_type, src, dst = item
            
            if item_type == NODE:
                if not isinstance(src, str) or not isinstance(dst, dict):
                    raise ValueError("NODE malformed")
                node_name = src
                node_attrs = dst
                if node_name in self.nodes:
                    raise ValueError(f"Duplicate node: {node_name}")
                self.nodes[node_name] = Node(node_name, node_attrs)
            elif item_type == EDGE:
                if not isinstance(src, str) or not isinstance(dst, str) or not isinstance(self.nodes.get(src), Node) or not isinstance(self.nodes.get(dst), Node):
                    raise ValueError("EDGE malformed")
                edge_src = src
                edge_dst = dst
                edge_attrs = {}
                self.edges.append(Edge(edge_src, edge_dst, edge_attrs))
            elif item_type == ATTR:
                if not isinstance(src, str) or not isinstance(dst, dict):
                    raise ValueError("ATTR malformed")
                attr_key = src
                attr_value = dst
                self.attrs[attr_key] = attr_value
            else:
                raise ValueError("Unknown item type")
