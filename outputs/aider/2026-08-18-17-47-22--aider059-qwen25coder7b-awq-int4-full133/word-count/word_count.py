import re
from collections import Counter

def count_words(sentence):
    # Convert the sentence to lowercase to ensure case insensitivity
    sentence = sentence.lower()
    
    # Use regex to split the sentence into words, handling contractions, punctuation, and underscores
    words = re.findall(r"\b\w+(?:'\w+)?(?:_\w+)*\b", sentence)
    
    # Count the occurrences of each word
    word_counts = Counter(words)
    
    return dict(word_counts)
