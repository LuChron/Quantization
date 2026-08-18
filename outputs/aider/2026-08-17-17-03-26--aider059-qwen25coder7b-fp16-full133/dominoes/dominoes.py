def can_chain(dominoes):
    def backtrack(chain, remaining):
        if not remaining:
            return chain
        
        last = chain[-1][1]
        for i, (a, b) in enumerate(remaining):
            if a == last:
                result = backtrack(chain + [(a, b)], remaining[:i] + remaining[i+1:])
                if result:
                    return result
            elif b == last:
                result = backtrack(chain + [(b, a)], remaining[:i] + remaining[i+1:])
                if result:
                    return result
        return None
    
    for i, (a, b) in enumerate(dominoes):
        result = backtrack([(a, b)], dominoes[:i] + dominoes[i+1:])
        if result:
            return result
        result = backtrack([(b, a)], dominoes[:i] + dominoes[i+1:])
        if result:
            return result
    return None
