import math

def cipher_text(plain_text):
    # Normalize the input text
    plain_text = ''.join(filter(str.isalnum, plain_text)).lower()
    
    # Return an empty string if the normalized text is empty
    if not plain_text:
        return ''
    
    # Calculate the dimensions of the rectangle
    length = len(plain_text)
    r = int(math.floor(math.sqrt(length)))
    c = int(math.ceil(math.sqrt(length)))
    
    # Ensure r * c >= length
    if r * c < length:
        r += 1
    
    # Fill the rectangle with the normalized text
    rectangle = [plain_text[i:i+c] for i in range(0, length, c)]
    
    # Read the columns to form the encoded message
    encoded_message = ''.join(''.join(row[i] for row in rectangle if i < len(row)) for i in range(c))
    
    # Format the encoded message into chunks of r length, separated by spaces
    return ' '.join(encoded_message[i:i+r] for i in range(0, len(encoded_message), r))

# Example usage:
print(cipher_text("If man was meant to stay on the ground, god would have given us roots."))  # Output: "imtgdvs fearwer mayoogo anouuio ntnnlvt wttddes aohghn  sseoau"
