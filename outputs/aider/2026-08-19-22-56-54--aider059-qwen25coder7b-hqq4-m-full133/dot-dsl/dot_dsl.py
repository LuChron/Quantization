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
        self.nodes = []
        self.edges = []
        self.attrs = {}

        if data:
            self.parse_data(data)

    def parse_data(self, data):
        for item in data:
            if len(item) != 3:
                raise TypeError("Graph data malformed")

            kind, key, value = item

            if kind == ATTR:
                if not isinstance(key, str) or not isinstance(value, dict):
                    raise ValueError(f"ATTR malformed: key must be a string and value must be a dictionary")
                self.attrs[key] = value
            elif kind == NODE:
                if not isinstance(key, str) or not isinstance(value, dict):
                    raise ValueError(f"NODE malformed: key must be a string and value must be a dictionary")
                self.nodes.append(Node(key, value))
            elif kind == EDGE:
                if not isinstance(key, tuple) or len(key) != 2 or not isinstance(value, dict):
                    raise ValueError(f"EDGE malformed: key must be a tuple of two strings and value must be a dictionary")
                src, dst = key
                self.edges.append(Edge(src, dst, value))
            else:
                raise ValueError(f"Unknown kind: {kind}")
