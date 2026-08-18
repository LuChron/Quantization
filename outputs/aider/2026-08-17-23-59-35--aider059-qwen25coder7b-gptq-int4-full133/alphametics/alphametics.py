from itertools import permutations

def solve(puzzle):
    # Extract unique letters from the puzzle
    letters = ''.join(set(filter(str.isalpha, puzzle)))
    
    # Remove spaces from the puzzle
    puzzle = puzzle.replace(' ', '')
    
    # Generate all possible permutations of digits for the unique letters
    for perm in permutations('0123456789', len(letters)):
        # Create a mapping from letters to digits
        trans = str.maketrans(letters, ''.join(perm))
        
        # Replace letters in the puzzle with digits
        equation = puzzle.translate(trans)
        
        # Split the equation into left-hand side and right-hand side
        lhs, rhs = equation.split('=')
        
        # Convert to integers
        lhs_value = int(lhs)
        rhs_value = int(rhs)
        
        # Check if the equation holds true
        if lhs_value + rhs_value == rhs_value:
            # Ensure no leading zeros
            if any(word[0] == '0' for word in [lhs, rhs]):
                continue
            
            return {letters[i]: perm[i] for i in range(len(letters))}
    
    raise ValueError("No solution found")
