def encode(plain_text, a, b):
    def is_coprime(x, y):
        while y != 0:
            (x, y) = (y, x % y)
        return x == 1

    if not is_coprime(a, 26):
        raise ValueError("a and m must be coprime.")

    encoded_chars = []
    for char in plain_text.lower():
        if char.isalpha():
            i = ord(char) - ord('a')
            encoded_char = chr((a * i + b) % 26 + ord('a'))
            encoded_chars.append(encoded_char)
    
    grouped_encoded_text = ' '.join([''.join(group) for group in [encoded_chars[i:i+5] for i in range(0, len(encoded_chars), 5)]])
    return grouped_encoded_text


def decode(ciphered_text, a, b):
    def is_coprime(x, y):
        while y != 0:
            (x, y) = (y, x % y)
        return x == 1

    if not is_coprime(a, 26):
        raise ValueError("a and m must be coprime.")

    decoded_chars = []
    a_inv = pow(a, -1, 26)  # Modular multiplicative inverse of a modulo 26
    for char in ciphered_text.replace(' ', '').lower():
        if char.isalpha():
            y = ord(char) - ord('a')
            decoded_char = chr((a_inv * (y - b)) % 26 + ord('a'))
            decoded_chars.append(decoded_char)
    
    return ''.join(decoded_chars)
