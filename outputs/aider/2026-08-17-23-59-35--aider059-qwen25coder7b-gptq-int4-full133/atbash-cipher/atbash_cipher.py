def encode(plain_text):
    # Create the Atbash mapping
    atbash_mapping = str.maketrans('abcdefghijklmnopqrstuvwxyz', 'zyxwvutsrqponmlkjihgfedcba')
    
    # Remove non-alphanumeric characters and convert to lowercase
    cleaned_text = ''.join(filter(lambda x: x.isalnum(), plain_text)).lower()
    
    # Encode the text using the Atbash mapping
    encoded_text = ''.join(char.translate(atbash_mapping) if char.isalpha() else char for char in cleaned_text)
    
    # Group the encoded text into chunks of 5 characters
    grouped_encoded_text = ' '.join(encoded_text[i:i+5] for i in range(0, len(encoded_text), 5))
    
    return grouped_encoded_text


def decode(ciphered_text):
    # Create the Atbash mapping
    atbash_mapping = str.maketrans('abcdefghijklmnopqrstuvwxyz', 'zyxwvutsrqponmlkjihgfedcba')
    
    # Reverse the mapping to decode
    reversed_mapping = str.maketrans('zyxwvutsrqponmlkjihgfedcba', 'abcdefghijklmnopqrstuvwxyz')
    
    # Remove spaces and decode the text using the reversed Atbash mapping
    decoded_text = ciphered_text.replace(' ', '').translate(reversed_mapping)
    
    return decoded_text
