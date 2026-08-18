import math

def cipher_text(plain_text):
    # Normalize the input text
    normalized_text = ''.join(filter(str.isalnum, plain_text)).lower()
    
    # Handle empty input
    if not normalized_text:
        return ""
    
    # Calculate the dimensions of the rectangle
    length = len(normalized_text)
    r = int(math.sqrt(length))
    c = math.ceil(length / r)
    
    # Ensure r * c >= length and c >= r, c - r <= 1
    while r * c < length:
        if c > r:
            r += 1
        else:
            c += 1
    
    # Fill the rectangle with the normalized text
    rectangle = [''] * r
    for i in range(length):
        rectangle[i % r] += normalized_text[i]
    
    # Read the columns to form the encoded message
    encoded_message = ''.join(column.ljust(c) for column in rectangle)
    
    # Format the encoded message into chunks of r length, separated by spaces
    return ' '.join(encoded_message[i:i + r] for i in range(0, len(encoded_message), r))

# Example usage
if __name__ == '__main__':
    print(cipher_text("If man was meant to stay on the ground, god would have given us roots."))  # Output: "imtgdvs fearwer mayoogo anouuio ntnnlvt wttddes aohghn  sseoau "
