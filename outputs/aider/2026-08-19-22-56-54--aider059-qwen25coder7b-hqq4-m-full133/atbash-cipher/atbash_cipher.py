def encode(plain_text):
    # Create the Atbash mapping
    atbash_mapping = {chr(i): chr(122 - (i - 97)) for i in range(97, 123)}
    
    # Filter out non-letter characters and convert to lowercase
    filtered_text = ''.join(filter(lambda x: x.isalpha() or x.isdigit(), plain_text.lower()))
    
    # Encode the text using the Atbash mapping
    encoded_text = ''.join(atbash_mapping.get(char, char) for char in filtered_text)
    
    # Group the encoded text into chunks of 5 characters
    grouped_encoded_text = ' '.join(encoded_text[i:i+5] for i in range(0, len(encoded_text), 5))
    
    return grouped_encoded_text


def decode(ciphered_text):
    # Create the Atbash mapping
    atbash_mapping = {chr(i): chr(122 - (i - 97)) for i in range(97, 123)}
    
    # Remove spaces and filter out non-letter characters
    filtered_text = ''.join(filter(lambda x: x.isalpha() or x.isdigit(), ciphered_text.lower()))
    
    # Decode the text using the Atbash mapping
    decoded_text = ''.join(atbash_mapping.get(char, char) for char in filtered_text)
    
    return decoded_text
