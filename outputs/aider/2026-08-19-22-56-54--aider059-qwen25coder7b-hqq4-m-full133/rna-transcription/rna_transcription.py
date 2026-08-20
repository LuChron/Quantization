def to_rna(dna_strand):
    # Create a dictionary to map DNA nucleotides to their RNA complements
    complement = {
        'G': 'C',
        'C': 'G',
        'T': 'A',
        'A': 'U'
    }
    
    # Use a list comprehension to build the RNA strand
    rna_strand = ''.join([complement[nucleotide] for nucleotide in dna_strand])
    
    return rna_strand
