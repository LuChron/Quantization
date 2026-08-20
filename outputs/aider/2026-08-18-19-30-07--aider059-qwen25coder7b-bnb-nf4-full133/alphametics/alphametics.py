from itertools import permutations

def solve(puzzle):
    # Check if the puzzle is in the form "X + Y = Z"
    if ' = ' in puzzle:
        words, result = puzzle.split(' = ')
        words = words.split(' + ')
    elif '==' in puzzle:
        result, words = puzzle.split('==')
        words = words.split(' + ')
    else:
        raise ValueError("Invalid puzzle format")

    # Get all unique letters in the puzzle
    letters = set(''.join(words + [result]))

    # Generate all possible digit mappings for the letters
    for perm in permutations(range(10), len(letters)):
        # Create a mapping from letters to digits
        letter_to_digit = dict(zip(letters, perm))
        
        # Convert words and result to their numeric equivalents
        numeric_words = [''.join(str(letter_to_digit[l]) for l in word) for word in words]
        numeric_result = ''.join(str(letter_to_digit[l]) for l in result)
        
        # Check if the equation holds
        if eval(' + '.join(numeric_words)) == int(numeric_result):
            if len(words) == 2:
                return ' + '.join(numeric_words) + ' = ' + numeric_result
            else:
                return letter_to_digit
    
    raise ValueError("No solution found")
