from itertools import combinations as comb

def combinations(target, size, exclude):
    # Generate all combinations of 'size' digits that sum up to 'target'
    all_combinations = []
    for combo in comb(range(1, 10), size):
        if sum(combo) == target and not any(digit in exclude for digit in combo):
            all_combinations.append(sorted(combo))
    
    return all_combinations
