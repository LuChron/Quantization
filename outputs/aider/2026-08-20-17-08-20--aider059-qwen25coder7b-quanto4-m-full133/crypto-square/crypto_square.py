import math

def cipher_text(plain_text):
    # Normalize the input text
    plain_text = ''.join(c.lower() for c in plain_text if c.isalnum())
    
    # Handle empty plaintext
    if not plain_text:
        return ''
    
    # Determine the dimensions of the rectangle
    length = len(plain_text)
    r = int(math.sqrt(length))
    c = r + 1 if length > r * r else r
    
    while r * c < length:
        c += 1
    
    # Fill the rectangle with the normalized text
    matrix = [plain_text[i * c:(i + 1) * c] for i in range(r)]
    
    # Read the columns to form the encoded message
    encoded_message = ''.join(matrix[j][i] for i in range(c) for j in range(r) if i < len(matrix[j]))
    
    # Format the encoded message into chunks of r length, separated by spaces
    formatted_message = []
    for i in range(0, len(encoded_message), r):
        chunk = encoded_message[i:i + r]
        formatted_message.append(chunk.ljust(r))  # Ensure the last chunk has trailing spaces
    
    return ' '.join(formatted_message)
