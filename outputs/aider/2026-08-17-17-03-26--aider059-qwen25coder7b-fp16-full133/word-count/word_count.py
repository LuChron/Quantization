import re
from collections import Counter

def count_words(sentence):
    # Convert the sentence to lower case
    sentence = sentence.lower()
    
    # Use regex to split the sentence into words, handling contractions and underscores
    words = re.findall(r"\b\w+(?:'\w+)?\b|\b\w+(?:_\w+)+\b", sentence)
    
    # Count the occurrences of each word
    word_counts = Counter(words)
    
    return dict(word_counts)
