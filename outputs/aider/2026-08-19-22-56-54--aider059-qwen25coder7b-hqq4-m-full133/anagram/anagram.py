def find_anagrams(word, candidates):
    # Normalize the target word by converting it to lowercase
    normalized_word = word.lower()
    
    # Initialize an empty list to store the anagrams
    anagrams = []
    
    # Iterate through each candidate word
    for candidate in candidates:
        # Normalize the candidate word by converting it to lowercase
        normalized_candidate = candidate.lower()
        
        # Check if the candidate word is not the same as the target word
        if candidate != word:
            # Check if the sorted characters of the normalized target word match the sorted characters of the normalized candidate word
            if sorted(normalized_word) == sorted(normalized_candidate):
                # If they match, add the original candidate word to the anagrams list
                anagrams.append(candidate)
    
    return anagrams
