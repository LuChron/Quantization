def is_isogram(string):
    # Convert the string to lowercase and remove non-alphanumeric characters except hyphens
    cleaned_string = ''.join(char.lower() for char in string if char.isalnum() or char == '-')
    
    # Use a set to track seen characters, excluding hyphens
    seen_chars = set()
    
    for char in cleaned_string:
        if char != '-' and char in seen_chars:
            return False
        seen_chars.add(char)
    
    return True
