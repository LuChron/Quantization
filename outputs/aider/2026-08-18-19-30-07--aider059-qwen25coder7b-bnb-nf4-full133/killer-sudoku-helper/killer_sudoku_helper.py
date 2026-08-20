from itertools import combinations as comb

def combinations(target, size, exclude):
    # Generate all combinations of digits from 1 to 9
    all_digits = list(range(1, 10))
    valid_combinations = []
    
    # Check all combinations of the specified size
    for combo in comb(all_digits, size):
        if sum(combo) == target and set(exclude).isdisjoint(combo):
            valid_combinations.append(sorted(combo))
    
    return valid_combinations
