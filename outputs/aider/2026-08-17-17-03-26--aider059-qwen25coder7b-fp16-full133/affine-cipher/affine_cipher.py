def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def encode(plain_text, a, b):
    if gcd(a, 26) != 1:
        raise ValueError("a and m must be coprime.")

    encoded_text = []
    for char in plain_text.lower():
        if char.isalpha():
            i = ord(char) - ord('a')
            y = (a * i + b) % 26
            encoded_text.append(chr(y + ord('a')))
        elif char.isdigit():
            encoded_text.append(char)
    
    # Convert each character in encoded_text to a string before joining
    grouped_text = ' '.join(str(char) for char in encoded_text).upper()
    return grouped_text

def decode(ciphered_text, a, b):
    if gcd(a, 26) != 1:
        raise ValueError("a and m must be coprime.")

    decoded_text = []
    a_inv = pow(a, -1, 26)
    for char in ciphered_text.replace(" ", "").lower():
        if char.isalpha():
            y = ord(char) - ord('a')
            i = (a_inv * (y - b)) % 26
            decoded_text.append(chr(i + ord('a')))
        elif char.isdigit():
            decoded_text.append(char)
    
    return ''.join(decoded_text)
