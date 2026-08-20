from itertools import permutations

def solve(puzzle):
    # Extract unique letters from the puzzle
    letters = ''.join(set(filter(str.isalpha, puzzle)))
    
    # Generate all possible digit assignments for the letters
    for perm in permutations('0123456789', len(letters)):
        # Create a mapping from letters to digits
        digit_map = dict(zip(letters, perm))
        
        # Replace letters in the puzzle with their corresponding digits
        left_side = ''.join(digit_map[char] for char in puzzle if char.isalpha())
        right_side = ''.join(digit_map[char] for char in puzzle if char.isdigit())
        
        # Check if the equation holds and no leading digit is zero
        if left_side.isdigit() and right_side.isdigit():
            left_value = int(left_side)
            right_value = int(right_side)
            if eval(f"{left_value} + {right_value}") == right_value and all(digit_map[word[0]] != '0' for word in puzzle.split() if word[0].isalpha()):
                return digit_map
    
    return None
