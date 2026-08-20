import re
from collections import Counter

def count_words(sentence):
    # Normalize the case
    sentence = sentence.lower()
    
    # Use regex to split the sentence into words, handling contractions and punctuation
    words = re.findall(r"\b\w+(?:'\w+)?\b", sentence)
    
    # Replace underscores with spaces to treat them as word separators
    words = [word.replace('_', ' ') for word in words]
    
    # Split words again to handle cases where underscores were part of the original word
    words = re.findall(r"\b\w+\b", ' '.join(words))
    
    # Count the occurrences of each word
    word_counts = Counter(words)
    
    return dict(word_counts)
