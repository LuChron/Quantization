def is_isogram(string):
    # Convert the string to lowercase and remove non-alphabetic characters
    cleaned_string = ''.join(char.lower() for char in string if char.isalpha())
    
    # Check if the length of the set of characters is equal to the length of the cleaned string
    return len(cleaned_string) == len(set(cleaned_string))
