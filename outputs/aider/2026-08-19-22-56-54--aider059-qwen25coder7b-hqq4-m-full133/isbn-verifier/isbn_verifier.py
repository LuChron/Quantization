def is_valid(isbn):
    # Remove hyphens and convert to list of characters
    cleaned_isbn = isbn.replace('-', '')
    
    # Check if the length is exactly 10 characters
    if len(cleaned_isbn) != 10:
        return False
    
    # Initialize sum for the checksum calculation
    total_sum = 0
    
    # Iterate over the first 9 characters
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
    
    # Check if the checksum is divisible by 11
    return total_sum % 11 == 0
