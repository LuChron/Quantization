def find_anagrams(word, candidates):
    # Normalize the target word by converting it to lowercase
    normalized_word = sorted(word.lower())
    
    # Initialize an empty list to store the anagrams
    anagrams = []
    
    # Iterate through each candidate word
    for candidate in candidates:
        # Normalize the candidate word by converting it to lowercase
        normalized_candidate = sorted(candidate.lower())
        
        # Check if the normalized candidate matches the normalized word
        # and ensure the candidate is not the same as the target word
        if normalized_candidate == normalized_word and candidate != word:
            anagrams.append(candidate)
    
    return anagrams
