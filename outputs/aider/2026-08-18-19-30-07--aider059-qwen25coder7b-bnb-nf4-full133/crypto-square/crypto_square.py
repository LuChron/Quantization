import math

def cipher_text(plain_text):
    # Normalize the input text
    normalized_text = ''.join(filter(str.isalnum, plain_text)).lower()
    
    # Handle empty input
    if not normalized_text:
        return ''
    
    # Calculate the dimensions of the rectangle
    length = len(normalized_text)
    rows = int(math.ceil(math.sqrt(length)))
    cols = int(math.floor(math.sqrt(length)))
    
    # Ensure the rectangle is at least as wide as tall
    if rows * cols < length:
        cols += 1
    
    # Fill the rectangle with the normalized text
    rectangle = [''] * rows
    index = 0
    for i in range(rows):
        for j in range(cols):
            if index < length:
                rectangle[i] += normalized_text[index]
                index += 1
    
    # Read the columns to form the encoded message
    encoded_message = []
    for col in range(cols):
        for row in range(rows):
            if col < len(rectangle[row]):
                encoded_message.append(rectangle[row][col])
    
    # Join the encoded message into chunks of 'rows' length, separated by spaces
    result = ' '.join(''.join(encoded_message[i:i + rows]) for i in range(0, len(encoded_message), rows))
    
    return result.strip()
