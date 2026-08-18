def transpose(text):
    # Split the input text into rows
    rows = text.split('\n')
    
    # Determine the maximum length of the rows
    max_length = max(len(row) for row in rows)
    
    # Pad shorter rows with spaces on the left
    padded_rows = [row.rjust(max_length) for row in rows]
    
    # Transpose the rows into columns
    transposed_columns = [''.join(column).rstrip() for column in zip(*padded_rows)]
    
    # Join the columns back into a single string with newline characters
    transposed_text = '\n'.join(transposed_columns)
    
    return transposed_text
