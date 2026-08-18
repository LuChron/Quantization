import math

def cipher_text(plain_text):
    # Normalize the input text
    normalized_text = ''.join(filter(str.isalnum, plain_text)).lower()
    
    # Handle empty string case
    if not normalized_text:
        return ''
    
    # Calculate the dimensions of the rectangle
    length = len(normalized_text)
    c = math.ceil(math.sqrt(length))
    r = math.ceil(length / c)
    
    # Fill the rectangle with the normalized text
    rectangle = [''] * r
    for i in range(r):
        for j in range(c):
            if i * c + j < length:
                rectangle[i] += normalized_text[i * c + j]
    
    # Read the columns from top to bottom to form the encoded message
    encoded_message = []
    for j in range(c):
        for i in range(r):
            if j < len(rectangle[i]):
                encoded_message.append(rectangle[i][j])
    
    # Format the encoded message into chunks of r length, separated by spaces
    chunks = ["".join(encoded_message[i:i + r]) for i in range(0, len(encoded_message), r)]
    final_message = ' '.join(chunks)
    
    return final_message
