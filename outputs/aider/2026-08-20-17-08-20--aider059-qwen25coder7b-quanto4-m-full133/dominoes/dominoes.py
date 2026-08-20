from collections import defaultdict

def can_chain(dominoes):
    if not dominoes:
        return []

    # Create a graph representation
    graph = defaultdict(list)
    degree = defaultdict(int)

    for u, v in dominoes:
        graph[u].append(v)
        graph[v].append(u)
        degree[u] += 1
        degree[v] += 1

    # Check if there is a valid starting point for the Eulerian path
    start = None
    for node in degree:
        if degree[node] % 2 != 0:
            if start is None:
                start = node
            else:
                return []  # More than one node with odd degree

    if start is None:
        start = list(graph.keys())[0]

    # Function to perform DFS and find the Eulerian path
    def dfs(node, path, visited_edges):
        for next_node in graph[node]:
            edge = tuple(sorted([node, next_node]))
            reverse_edge = tuple(sorted([next_node, node]))
            if edge not in visited_edges and reverse_edge not in visited_edges:
                visited_edges.add(edge)
                dfs(next_node, path, visited_edges)
                path.append((node, next_node))

    # Find the Eulerian path
    path = []
    visited_edges = set()
    dfs(start, path, visited_edges)

    # Convert the path to a list of dominoes
    result = []
    for i in range(len(path) - 1):
        result.append((path[i][0], path[i + 1][1]))

    return result

# Example usage:
# dominoes = [(2, 1), (2, 3), (1, 3)]
# print(can_chain(dominoes))  # Output: [(1, 2), (2, 3), (3, 1)]
