from itertools import combinations as comb

def combinations(target, size, exclude):
    # Generate all combinations of 'size' digits that sum up to 'target'
    all_combinations = list(comb(range(1, 10), size))
    
    # Convert tuples to lists
    all_combinations = [list(combo) for combo in all_combinations]
    
    # Filter out combinations that include any excluded digits
    valid_combinations = [combo for combo in all_combinations if not any(digit in combo for digit in exclude)]
    
    # Sort the valid combinations
    valid_combinations.sort()
    
    return valid_combinations
