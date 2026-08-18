import re
from collections import Counter

def count_words(sentence):
    # Convert to lower case to make the count case insensitive
    sentence = sentence.lower()
    
    # Use regex to split the sentence into words, handling contractions and underscores
    words = re.findall(r"\b\w+(?:'\w+)?\b", sentence)
    
    # Replace underscores with spaces to handle non-alphanumeric characters
    words = [word.replace('_', ' ') for word in words]
    
    # Count the occurrences of each word
    word_counts = Counter(words)
    
    return dict(word_counts)
