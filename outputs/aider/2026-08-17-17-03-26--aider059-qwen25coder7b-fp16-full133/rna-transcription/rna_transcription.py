def to_rna(dna_strand):
    # Define the mapping from DNA to RNA
    complement = {
        'G': 'C',
        'C': 'G',
        'T': 'A',
        'A': 'U'
    }
    
    # Build the RNA strand by translating each DNA nucleotide
    rna_strand = ''.join(complement[nucleotide] for nucleotide in dna_strand)
    
    return rna_strand
