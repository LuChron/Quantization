from math import gcd

def encode(plain_text, a, b):
    if gcd(a, 26) != 1:
        raise ValueError("a and m must be coprime.")
    
    encoded_text = []
    for char in plain_text:
        if char.isalpha():
            offset = ord('a') if char.islower() else ord('A')
            encoded_char = chr((a * (ord(char) - offset) + b) % 26 + offset)
            encoded_text.append(encoded_char)
        elif char.isdigit():
            encoded_text.append(char)
    
    # Filter out any empty strings and join the remaining elements
    grouped_text = ' '.join(filter(None, [encoded_text[i:i+5] for i in range(0, len(encoded_text), 5)]))
    return ''.join(grouped_text)


def decode(ciphered_text, a, b):
    if gcd(a, 26) != 1:
        raise ValueError("a and m must be coprime.")
    
    decoded_text = []
    a_inv = pow(a, -1, 26)  # Modular multiplicative inverse of a modulo 26
    
    for char in ciphered_text:
        if char.isalpha():
            offset = ord('a') if char.islower() else ord('A')
            decoded_char = chr((a_inv * (ord(char) - offset - b)) % 26 + offset)
            decoded_text.append(decoded_char)
        elif char.isdigit():
            decoded_text.append(char)
    
    return ''.join(decoded_text)
