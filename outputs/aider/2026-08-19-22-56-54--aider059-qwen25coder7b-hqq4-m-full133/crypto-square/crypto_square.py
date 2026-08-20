import math

def cipher_text(plain_text):
    # Normalize the input text
    normalized_text = ''.join(filter(str.isalnum, plain_text)).lower()
    
    # Handle empty input
    if not normalized_text:
        return ''
    
    # Calculate the dimensions of the rectangle
    length = len(normalized_text)
    col = math.ceil(math.sqrt(length))
    row = math.ceil(length / col)
    
    # Create the rectangle
    rectangle = [''] * row
    for i in range(col):
        for j in range(row):
            index = i + j * col
            if index < length:
                rectangle[j] += normalized_text[index]
    
    # Read the columns to form the encoded message
    encoded_message = ''.join(rectangle)
    
    # Format the encoded message into chunks of r length, separated by spaces
    chunk_size = row
    chunks = [encoded_message[i:i+chunk_size].rstrip() for i in range(0, len(encoded_message), chunk_size)]
    
    return ' '.join(chunks)
