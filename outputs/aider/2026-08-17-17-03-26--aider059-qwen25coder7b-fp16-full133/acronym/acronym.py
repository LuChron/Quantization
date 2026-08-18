import re

def abbreviate(words):
    # Replace hyphens and underscores with spaces and remove other punctuation
    cleaned_words = re.sub(r'[^\w\s-_]', '', words).replace('-', ' ').replace('_', ' ')
    
    # Split the cleaned words into individual words
    words_list = cleaned_words.split()
    
    # Take the first letter of each word and convert to uppercase
    acronym = ''.join(word[0].upper() for word in words_list)
    
    return acronym
