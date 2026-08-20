import re

def abbreviate(words):
    # Remove punctuation except hyphens and underscores, and split the words
    cleaned_words = re.sub(r'[^\w\s-]', '', words).replace('_', '').split()
    
    # Take the first letter of each word and convert to uppercase
    acronym = ''.join(word[0].upper() for word in cleaned_words)
    
    return acronym
