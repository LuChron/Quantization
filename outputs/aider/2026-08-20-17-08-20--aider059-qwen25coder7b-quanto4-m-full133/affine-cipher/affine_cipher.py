import string

def is_coprime(a, m):
    def gcd(x, y):
        while y != 0:
            (x, y) = (y, x % y)
        return x
    
    return gcd(a, m) == 1

def encode(plain_text, a, b):
    if not is_coprime(a, 26):
        raise ValueError("a and m must be coprime.")
    
    alphabet = string.ascii_lowercase
    encoded_text = []
    
    for char in plain_text.lower():
        if char.isalpha():
            i = alphabet.index(char)
            y = (a * i + b) % 26
            encoded_text.append(alphabet[y])
        elif char.isdigit():
            encoded_text.append(char)
    
    grouped_encoded_text = ' '.join(''.join(encoded_text[i:i+5]) for i in range(0, len(encoded_text), 5))
    return grouped_encoded_text

def decode(ciphered_text, a, b):
    if not is_coprime(a, 26):
        raise ValueError("a and m must be coprime.")
    
    alphabet = string.ascii_lowercase
    decoded_text = []
    a_inv = pow(a, -1, 26)  # Modular multiplicative inverse of a modulo 26
    
    for char in ciphered_text.replace(" ", "").lower():
        if char.isalpha():
            y = alphabet.index(char)
            i = (a_inv * (y - b)) % 26
            decoded_text.append(alphabet[i])
        elif char.isdigit():
            decoded_text.append(char)
    
    return ''.join(decoded_text)
