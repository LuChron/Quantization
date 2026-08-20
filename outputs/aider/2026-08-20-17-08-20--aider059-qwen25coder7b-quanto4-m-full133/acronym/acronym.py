import re

def abbreviate(words):
    # Replace hyphens and underscores with spaces and remove all other punctuation
    cleaned_words = re.sub(r'[^\w\s]', '', words).replace('-', ' ').replace('_', ' ')
    
    # Split the cleaned words into individual words
    word_list = cleaned_words.split()
    
    # Take the first letter of each word and convert it to uppercase
    acronym = ''.join(word[0].upper() for word in word_list)
    
    return acronym
