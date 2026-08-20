from itertools import combinations as comb

def combinations(target, size, exclude):
    # Generate all combinations of the required size from the range 1 to 9
    all_combinations = list(comb(range(1, 10), size))
    
    # Filter out combinations that include excluded digits
    valid_combinations = [list(combo) for combo in all_combinations if not set(exclude).intersection(combo)]
    
    # Filter out combinations that do not sum up to the target
    valid_combinations = [combo for combo in valid_combinations if sum(combo) == target]
    
    # Sort the valid combinations
    valid_combinations.sort()
    
    return valid_combinations
