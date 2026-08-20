from itertools import permutations

def solve(puzzle):
    # Remove whitespace from the puzzle
    puzzle = puzzle.replace(' ', '')
    
    # Extract unique letters from the puzzle
    letters = ''.join(set(c for c in puzzle if c.isalpha()))
    
    # Generate all possible permutations of digits for the letters
    for perm in permutations('0123456789', len(letters)):
        # Create a mapping from letters to digits
        trans = str.maketrans(letters, ''.join(perm))
        
        # Replace letters in the puzzle with digits
        equation = puzzle.translate(trans)
        
        # Split the equation into left and right parts
        left, right = equation.split('=')
        
        # Strip whitespace and convert to integers
        left = int(left.strip())
        right = int(right.strip())
        
        # Check if the equation holds and no leading digit is zero
        if left + right == right and all(int(digit) != 0 for digit in equation if digit.isdigit()):
            return {letter: int(digit) for letter, digit in zip(letters, perm)}
    
    raise ValueError("No solution found")
