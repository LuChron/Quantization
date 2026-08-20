def is_isogram(string):
    # Remove spaces and hyphens
    normalized_string = ''.join(char.lower() for char in string if char.isalnum())
    
    # Use a set to track seen characters
    seen_chars = set()
    
    for char in normalized_string:
        if char in seen_chars:
            return False
        seen_chars.add(char)
    
    return True
