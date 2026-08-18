from itertools import permutations

def solve(puzzle):
    # Extract unique letters from the puzzle
    letters = ''.join(set(c for c in puzzle if c.isalpha()))
    
    # Generate all possible permutations of digits for the letters
    for perm in permutations('0123456789', len(letters)):
        # Create a mapping from letters to digits
        trans = str.maketrans(letters, ''.join(perm))
        
        # Replace letters in the puzzle with digits
        equation = puzzle.translate(trans)
        
        # Split the equation into left and right parts
        left, right = equation.split('==')
        
        # Remove spaces and convert to integers
        left = int(left.replace(' ', ''))
        right = int(right.replace(' ', ''))
        
        # Check if the equation holds and no leading digit is zero
        if left + int(equation.split('+')[1].replace(' ', '')) == right and \
           all(int(digit) != 0 for digit in perm[:len(letters)]):
            return {letters[i]: int(perm[i]) for i in range(len(letters))}
    
    raise ValueError("No solution found")
