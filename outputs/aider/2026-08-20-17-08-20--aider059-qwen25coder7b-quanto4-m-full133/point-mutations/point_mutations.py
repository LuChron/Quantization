def hamming_distance(dna_strand_1, dna_strand_2):
    # Initialize the Hamming distance counter
    distance = 0
    
    # Iterate over the nucleotides in both strands
    for nucleotide1, nucleotide2 in zip(dna_strand_1, dna_strand_2):
        # Increment the distance counter if the nucleotides differ
        if nucleotide1 != nucleotide2:
            distance += 1
    
    # Return the total Hamming distance
    return distance
