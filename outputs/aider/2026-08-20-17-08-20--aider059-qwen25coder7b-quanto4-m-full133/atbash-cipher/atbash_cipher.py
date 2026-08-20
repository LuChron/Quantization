def encode(plain_text):
    # Create the Atbash mapping
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    reversed_alphabet = alphabet[::-1]
    mapping = str.maketrans(alphabet + alphabet.upper(), reversed_alphabet + reversed_alphabet.upper())
    
    # Encode the plain text
    encoded_text = ''.join(char.translate(mapping) for char in plain_text.lower() if char.isalnum()).replace(' ', '')
    
    # Group the encoded text into chunks of 5
    grouped_text = ' '.join(encoded_text[i:i+5] for i in range(0, len(encoded_text), 5))
    
    return grouped_text


def decode(ciphered_text):
    # Create the Atbash mapping
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    reversed_alphabet = alphabet[::-1]
    mapping = str.maketrans(reversed_alphabet + reversed_alphabet.upper(), alphabet + alphabet.upper())
    
    # Decode the ciphered text
    decoded_text = ''.join(char.translate(mapping) for char in ciphered_text.replace(' ', '').lower())
    
    return decoded_text
