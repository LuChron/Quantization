def encode(plain_text):
    # Create the Atbash mapping
    atbash_mapping = {chr(i): chr(219 - i) for i in range(97, 123)}
    
    # Remove non-letter characters and convert to lowercase
    cleaned_text = ''.join(filter(str.isalpha, plain_text.lower()))
    
    # Encode the text
    encoded_text = ''.join(atbash_mapping[char] for char in cleaned_text)
    
    # Group the encoded text into chunks of 5 characters
    grouped_text = ' '.join(encoded_text[i:i+5] for i in range(0, len(encoded_text), 5))
    
    return grouped_text


def decode(ciphered_text):
    # Create the Atbash mapping
    atbash_mapping = {chr(i): chr(219 - i) for i in range(97, 123)}
    
    # Reverse the mapping for decoding
    reverse_mapping = {v: k for k, v in atbash_mapping.items()}
    
    # Decode the text
    decoded_text = ''.join(reverse_mapping.get(char, char) for char in ciphered_text.replace(' ', '').lower())
    
    return decoded_text
