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
            if not isinstance(item, tuple) or len(item) < 3:
                raise TypeError("Graph data malformed")
            
            kind, key = item[:2]
            value = item[2:] if len(item) > 2 else {}

            if kind == NODE:
                if not isinstance(key, str) or not isinstance(value, dict):
                    raise ValueError("NODE malformed")
                self.nodes[key] = Node(key, value)
            elif kind == EDGE:
                if not isinstance(key, tuple) or len(key) != 2 or not isinstance(value, dict):
                    raise ValueError("EDGE malformed")
                self.edges.append(Edge(key[0], key[1], value))
            elif kind == ATTR:
                if not isinstance(key, str) or not isinstance(value, dict):
                    raise ValueError("ATTR malformed")
                self.attrs[key] = value
            else:
                raise ValueError("Unknown kind")


# Example usage:
# graph_data = [
#     (ATTR, 'bgcolor', {'value': 'yellow'}),
#     (NODE, 'a', {'color': 'red'}),
#     (NODE, 'b', {'color': 'blue'}),
#     (EDGE, ('a', 'b'), {'color': 'green'})
# ]
# graph = Graph(graph_data)
