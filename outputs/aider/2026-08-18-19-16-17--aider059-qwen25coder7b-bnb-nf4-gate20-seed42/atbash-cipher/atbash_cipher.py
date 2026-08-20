def encode(plain_text):
    # Create the Atbash mapping
    atbash_mapping = 'zyxwvutsrqponmlkjihgfedcba'
    
    # Initialize the encoded result
    encoded_result = []
    
    # Iterate over each character in the plain text
    for char in plain_text.lower():
        if char.isalpha():
            # Replace the character with its Atbash counterpart
            encoded_result.append(atbash_mapping[ord(char) - ord('a')])
        elif char.isdigit():
            # Keep digits unchanged
            encoded_result.append(char)
    
    # Join the list into a single string
    encoded_string = ''.join(encoded_result)
    
    # Group the encoded string into chunks of 5 characters
    grouped_encoded_string = ' '.join(encoded_string[i:i+5] for i in range(0, len(encoded_string), 5))
    
    return grouped_encoded_string


def decode(ciphered_text):
    # Create the Atbash mapping
    atbash_mapping = 'zyxwvutsrqponmlkjihgfedcba'
    
    # Reverse the Atbash mapping
    reversed_atbash_mapping = {v: k for k, v in enumerate(atbash_mapping)}
    
    # Initialize the decoded result
    decoded_result = []
    
    # Iterate over each character in the cipher text
    for char in ciphered_text.replace(' ', '').lower():
        if char.isalpha():
            # Replace the character with its original counterpart
            decoded_result.append(reversed_atbash_mapping[char])
    
    # Join the list into a single string
    decoded_string = ''.join(decoded_result)
    
    return decoded_string
