import re
from collections import Counter

def count_words(sentence):
    # Convert the sentence to lower case
    sentence = sentence.lower()
    
    # Use regular expression to split the sentence into words
    # This handles contractions, punctuation, and underscores correctly
    words = re.findall(r"\b\w+(?:'\w+)?\b", sentence)
    
    # Replace underscores with spaces to treat them as word separators
    words = [word.replace('_', ' ') for word in words]
    
    # Count the occurrences of each word
    word_counts = Counter(words)
    
    return dict(word_counts)
