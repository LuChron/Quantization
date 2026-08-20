def can_chain(dominoes):
    def dfs(chain, remaining):
        if not remaining:
            return chain
        
        current = chain[-1][-1]
        for i, (a, b) in enumerate(remaining):
            if a == current:
                new_chain = dfs(chain + [(a, b)], remaining[:i] + remaining[i+1:])
                if new_chain:
                    return new_chain
            elif b == current:
                new_chain = dfs(chain + [(b, a)], remaining[:i] + remaining[i+1:])
                if new_chain:
                    return new_chain
        return None
    
    for i, (a, b) in enumerate(dominoes):
        result = dfs([(a, b)], dominoes[:i] + dominoes[i+1:])
        if result:
            return result
    return None
