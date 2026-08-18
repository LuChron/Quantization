def hamming_distance(dna_strand_1, dna_strand_2):
    # Initialize the count of differences
    distance = 0
    
    # Iterate over the nucleotides of both strands simultaneously
    for nucleotide1, nucleotide2 in zip(dna_strand_1, dna_strand_2):
        # Increment the count if the nucleotides differ
        if nucleotide1 != nucleotide2:
            distance += 1
    
    return distance
