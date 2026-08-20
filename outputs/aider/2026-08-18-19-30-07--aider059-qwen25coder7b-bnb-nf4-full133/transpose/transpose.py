def transpose(text):
    # Split the input text into rows
    rows = text.split('\n')
    
    # Determine the maximum length of the rows
    max_length = max(len(row) for row in rows)
    
    # Pad shorter rows with spaces on the left
    padded_rows = [row.ljust(max_length) for row in rows]
    
    # Transpose the matrix
    transposed_rows = [''.join(row[i] for row in padded_rows).rstrip() for i in range(max_length)]
    
    # Join the transposed rows back into a single string
    return '\n'.join(transposed_rows)
