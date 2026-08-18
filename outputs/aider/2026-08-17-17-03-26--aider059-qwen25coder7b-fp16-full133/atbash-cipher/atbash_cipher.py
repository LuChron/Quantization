def encode(plain_text):
    # Create the Atbash mapping
    atbash_mapping = str.maketrans('abcdefghijklmnopqrstuvwxyz', 'zyxwvutsrqponmlkjihgfedcba')
    
    # Clean the text: remove non-alphanumeric characters and convert to lowercase
    cleaned_text = ''.join(filter(lambda x: x.isalnum(), plain_text)).lower()
    
    # Encode the text using the Atbash mapping
    encoded_text = cleaned_text.translate(atbash_mapping)
    
    # Group the encoded text into chunks of 5 characters
    grouped_encoded_text = ' '.join(encoded_text[i:i+5] for i in range(0, len(encoded_text), 5))
    
    return grouped_encoded_text


def decode(ciphered_text):
    # Create the Atbash mapping
    atbash_mapping = str.maketrans('abcdefghijklmnopqrstuvwxyz', 'zyxwvutsrqponmlkjihgfedcba')
    
    # Remove spaces and convert to lowercase
    cleaned_text = ciphered_text.replace(' ', '').lower()
    
    # Decode the text using the Atbash mapping
    decoded_text = cleaned_text.translate(atbash_mapping)
    
    return decoded_text
