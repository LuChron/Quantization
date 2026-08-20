def find_anagrams(word, candidates):
    # Normalize the target word by converting it to lowercase and sorting the characters
    normalized_word = sorted(word.lower())
    
    # Initialize an empty list to store the anagrams
    anagrams = []
    
    # Iterate through each candidate word
    for candidate in candidates:
        # Skip the candidate if it is the same as the target word
        if candidate.lower() == word.lower():
            continue
        
        # Normalize the candidate word by converting it to lowercase and sorting the characters
        normalized_candidate = sorted(candidate.lower())
        
        # Check if the normalized candidate matches the normalized target word
        if normalized_candidate == normalized_word:
            # Append the original candidate word to the anagrams list
            anagrams.append(candidate)
    
    return anagrams
