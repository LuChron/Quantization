from itertools import permutations

def solve(puzzle):
    # Remove null bytes from the puzzle
    puzzle = ''.join(c for c in puzzle if c != '\x00')
    
    # Extract unique letters from the puzzle
    letters = set(''.join(c for c in puzzle if c.isalpha()))
    
    # Generate all possible permutations of digits for these letters
    for perm in permutations(range(10), len(letters)):
        # Create a mapping from letters to digits
        letter_to_digit = dict(zip(letters, perm))
        
        # Replace letters in the puzzle with their corresponding digits
        equation_parts = [part.translate(str.maketrans(letter_to_digit)) for part in puzzle.split()]
        
        # Check if the equation is valid
        if eval('+'.join(equation_parts)) == int(equation_parts[-1]):
            return {letter: digit for letter, digit in letter_to_digit.items()}
    
    raise ValueError("No solution found")
