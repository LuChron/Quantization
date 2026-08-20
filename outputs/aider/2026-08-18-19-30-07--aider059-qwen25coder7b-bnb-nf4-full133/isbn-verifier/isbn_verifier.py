def is_valid(isbn):
    # Remove hyphens and convert to list of characters
    cleaned_isbn = isbn.replace('-', '')
    
    # Check if the cleaned ISBN has exactly 10 characters
    if len(cleaned_isbn) != 10:
        return False
    
    # Initialize sum for the checksum calculation
    total_sum = 0
    
    # Iterate over the characters and calculate the checksum
    for i, char in enumerate(cleaned_isbn):
        if char.isdigit():
            total_sum += int(char) * (10 - i)
        elif char == 'X' and i == 9:
            total_sum += 10 * (10 - i)
        else:
            return False
    
    # Check if the checksum is divisible by 11
    return total_sum % 11 == 0
