def find_anagrams(word, candidates):
    # Normalize the target word by sorting its characters
    normalized_word = ''.join(sorted(word.lower()))
    
    # Initialize a list to store the anagrams
    anagrams = []
    
    # Iterate through each candidate word
    for candidate in candidates:
        # Normalize the candidate word by sorting its characters
        normalized_candidate = ''.join(sorted(candidate.lower()))
        
        # Check if the normalized candidate matches the normalized word
        # and ensure the candidate is not the same as the target word
        if normalized_candidate == normalized_word and candidate.lower() != word.lower():
            anagrams.append(candidate)
    
    return anagrams
