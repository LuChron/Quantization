from collections import defaultdict, deque

def can_chain(dominoes):
    if not dominoes:
        return []

    # Step 1: Build the graph
    graph = defaultdict(list)
    degree = defaultdict(int)
    
    for a, b in dominoes:
        graph[a].append(b)
        graph[b].append(a)
        degree[a] += 1
        degree[b] += 1
    
    # Step 2: Find the starting point for the Eulerian path
    start = None
    odd_degree_count = 0
    
    for node, deg in degree.items():
        if deg % 2 != 0:
            odd_degree_count += 1
            start = node
    
    if odd_degree_count > 2:
        return []
    
    if start is None:
        start = next(iter(graph))
    
    # Step 3: Check if the graph is connected
    if not is_connected(graph, start):
        return []
    
    # Step 4: Find the Eulerian path
    def eulerian_path(node):
        result = []
        stack = [node]
        
        while stack:
            current = stack[-1]
            if graph[current]:
                next_node = graph[current].pop()
                stack.append(next_node)
            else:
                result.append(current)
                stack.pop()
        
        return result[::-1]
    
    path = eulerian_path(start)
    
    # Convert the path back to dominoes
    chain = []
    for i in range(len(path) - 1):
        for a, b in dominoes:
            if path[i] in (a, b) and path[i + 1] in (a, b):
                if a == path[i]:
                    chain.append((a, b))
                else:
                    chain.append((b, a))
                break
    
    return chain

def is_connected(graph, start):
    visited = set()
    queue = deque([start])
    
    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.add(node)
            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)
    
    return len(visited) == len(graph)
