def is_valid(isbn):
    # Remove hyphens and convert to list of characters
    cleaned_isbn = isbn.replace('-', '')
    
    # Check if the cleaned ISBN has exactly 10 characters
    if len(cleaned_isbn) != 10:
        return False
    
    # Initialize sum for the verification formula
    total_sum = 0
    
    # Iterate over the first 9 characters and apply the formula
    for i in range(9):
        char = cleaned_isbn[i]
        if not char.isdigit():
            return False
        total_sum += int(char) * (10 - i)
    
    # Handle the last character separately
    last_char = cleaned_isbn[9]
    if last_char == 'X':
        total_sum += 10
    elif last_char.isdigit():
        total_sum += int(last_char)
    else:
        return False
    
    # Check if the total sum modulo 11 is 0
    return total_sum % 11 == 0
