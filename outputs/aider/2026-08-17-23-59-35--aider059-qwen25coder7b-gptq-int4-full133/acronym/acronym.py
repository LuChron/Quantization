import re

def abbreviate(words):
    # Split the words using regex to handle hyphens, spaces, and underscores
    words_list = re.split(r'[ -_]+', words)
    
    # Extract the first letter of each word and convert to uppercase
    acronym = ''.join(word[0].upper() for word in words_list if word)
    
    return acronym
