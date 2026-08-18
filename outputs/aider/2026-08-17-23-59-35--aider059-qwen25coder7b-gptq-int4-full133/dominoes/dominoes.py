def can_chain(dominoes):
    def is_valid(chain, next_domino):
        if not chain:
            return True
        return chain[-1][1] == next_domino[0]

    def backtrack(chain, remaining):
        if not remaining:
            return chain
        
        for i in range(len(remaining)):
            if is_valid(chain, remaining[i]):
                result = backtrack(chain + [remaining[i]], remaining[:i] + remaining[i+1:])
                if result:
                    return result
        return None

    for i in range(len(dominoes)):
        result = backtrack([dominoes[i]], dominoes[:i] + dominoes[i+1:])
        if result:
            return result
    return None
