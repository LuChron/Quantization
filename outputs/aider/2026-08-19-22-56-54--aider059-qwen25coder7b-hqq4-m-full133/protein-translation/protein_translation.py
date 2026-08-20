def proteins(strand):
    # Dictionary mapping codons to proteins
    codon_to_protein = {
        'AUG': 'Methionine',
        'UUU': 'Phenylalanine', 'UUC': 'Phenylalanine',
        'UUA': 'Leucine', 'UUG': 'Leucine',
        'UCU': 'Serine', 'UCC': 'Serine', 'UCA': 'Serine', 'UCG': 'Serine',
        'UAU': 'Tyrosine', 'UAC': 'Tyrosine',
        'UGU': 'Cysteine', 'UGC': 'Cysteine',
        'UGG': 'Tryptophan',
        'UAA': 'STOP', 'UAG': 'STOP', 'UGA': 'STOP'
    }

    # Initialize an empty list to store the resulting proteins
    proteins_list = []

    # Iterate through the RNA strand in chunks of three nucleotides
    for i in range(0, len(strand), 3):
        codon = strand[i:i+3]
        protein = codon_to_protein.get(codon)
        
        # If the protein is a STOP codon, break the loop
        if protein == 'STOP':
            break
        
        # Append the protein to the list
        proteins_list.append(protein)

    return proteins_list
