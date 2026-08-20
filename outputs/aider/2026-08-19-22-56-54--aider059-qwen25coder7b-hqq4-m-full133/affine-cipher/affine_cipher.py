import string

def gcd(x, y):
    while y != 0:
        (x, y) = (y, x % y)
    return x

def encode(plain_text, a, b):
    if gcd(a, 26) != 1:
        raise ValueError("a and m must be coprime.")

    alphabet = string.ascii_lowercase
    encoded_text = []

    for char in plain_text.lower():
        if char.isalpha():
            index = alphabet.index(char)
            encoded_index = (a * index + b) % 26
            encoded_text.append(alphabet[encoded_index])
        elif char.isdigit():
            encoded_text.append(char)

    # Join all characters into a single string before grouping
    joined_encoded_text = ''.join(encoded_text)
    grouped_text = ' '.join(joined_encoded_text[i:i+5] for i in range(0, len(joined_encoded_text), 5))
    return grouped_text

def decode(ciphered_text, a, b):
    if gcd(a, 26) != 1:
        raise ValueError("a and m must be coprime.")

    alphabet = string.ascii_lowercase
    decoded_text = []
    a_inv = pow(a, -1, 26)  # Modular multiplicative inverse of a modulo 26

    for char in ciphered_text.replace(' ', '').lower():
        if char.isalpha():
            index = alphabet.index(char)
            decoded_index = (a_inv * (index - b)) % 26
            decoded_text.append(alphabet[decoded_index])
        elif char.isdigit():
            decoded_text.append(char)

    return ''.join(decoded_text)
