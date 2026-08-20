def is_isogram(string):
    # Convert the string to lowercase and remove non-alphabetic characters
    cleaned_string = ''.join(char.lower() for char in string if char.isalpha())
    
    # Use a set to track seen characters
    seen_chars = set()
    
    # Check each character
    for char in cleaned_string:
        if char in seen_chars:
            return False
        seen_chars.add(char)
    
    return True
