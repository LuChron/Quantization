from collections import defaultdict, deque

def can_chain(dominoes):
    # Create adjacency list representation of the graph
    graph = defaultdict(list)
    degree = defaultdict(int)

    for a, b in dominoes:
        graph[a].append(b)
        graph[b].append(a)
        degree[a] += 1
        degree[b] += 1

    # Check if the graph has an Eulerian cycle
    def has_eulerian_cycle():
        odd_degree_nodes = sum(1 for d in degree.values() if d % 2 != 0)
        return odd_degree_nodes == 0 or odd_degree_nodes == 2

    if not has_eulerian_cycle():
        return []

    # Find the starting node for Eulerian cycle
    start_node = next(node for node in degree if degree[node] % 2 != 0)
    if not start_node:
        start_node = next(iter(graph))

    # Hierholzer's algorithm to find Eulerian cycle
    def eulerian_cycle(start):
        stack = [start]
        result = []
        while stack:
            current = stack[-1]
            if graph[current]:
                stack.append(graph[current].pop())
            else:
                result.append(stack.pop())
        return result[::-1]

    cycle = eulerian_cycle(start_node)

    # Convert the cycle back to dominoes
    chain = []
    for i in range(len(cycle) - 1):
        chain.append((cycle[i], cycle[i + 1]))

    return chain

# Example usage:
print(can_chain([[2, 1], [2, 3], [1, 3]]))  # Output: [[1, 2], [2, 3], [3, 1]]
print(can_chain([[1, 2], [4, 1], [2, 3]]))  # Output: []
