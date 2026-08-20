import re

def abbreviate(words):
    # Split the words by hyphen and space, and remove punctuation
    cleaned_words = re.sub(r'[^\w\s-]', '', words).replace(' ', '-').split('-')
    
    # Take the first letter of each word and convert to uppercase
    acronym = ''.join(word[0].upper() for word in cleaned_words)
    
    return acronym
