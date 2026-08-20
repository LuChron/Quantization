def score(word):
    # Define the letter values
    letter_values = {
        'A': 1, 'E': 1, 'I': 1, 'O': 1, 'U': 1, 'L': 1, 'N': 1, 'R': 1, 'S': 1, 'T': 1,
        'D': 2, 'G': 2,
        'B': 3, 'C': 3, 'M': 3, 'P': 3,
        'F': 4, 'H': 4, 'V': 4, 'W': 4, 'Y': 4,
        'K': 5,
        'J': 8, 'X': 8,
        'Q': 10, 'Z': 10
    }
    
    # Initialize the score to zero
    total_score = 0
    
    # Convert the word to uppercase to handle both lowercase and uppercase inputs
    word_upper = word.upper()
    
    # Sum the values of the letters in the word
    for char in word_upper:
        if char in letter_values:
            total_score += letter_values[char]
    
    return total_score
