import re

def abbreviate(words):
    # Replace underscores with spaces and remove apostrophes
    cleaned_words = words.replace('_', ' ').replace("'", '')
    
    # Split the words by non-alphanumeric characters (excluding hyphens)
    words = re.findall(r'\b\w+\b', cleaned_words)
    
    # Take the first letter of each word and convert it to uppercase
    acronym = ''.join(word[0].upper() for word in words)
    
    return acronym
