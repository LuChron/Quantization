def encode(numbers):
    encoded_bytes = []
    for number in numbers:
        if not (0 <= number < 2**32):
            raise ValueError("Number out of range for 32-bit unsigned integer")
        
        bytes_ = []
        while True:
            # Extract the lower 7 bits
            byte = number & 0x7F
            number >>= 7
            
            # If there are more bytes to come, set the 8th bit
            if number > 0:
                byte |= 0x80
            
            bytes_.append(byte)
            
            # Break if no more bytes are left
            if number == 0:
                break
        
        # Reverse the list to get the correct order
        bytes_.reverse()
        
        # Append the reversed bytes to the result list
        encoded_bytes.extend(bytes_)
    
    return encoded_bytes


def decode(bytes_):
    decoded_numbers = []
    current_number = 0
    
    for byte in bytes_:
        if byte & 0x80 != 0:
            # If the 8th bit is set, continue building the number
            current_number = (current_number << 7) | (byte & 0x7F)
        else:
            # If the 8th bit is not set, we've reached the end of the current number
            current_number = (current_number << 7) | byte
            decoded_numbers.append(current_number)
            current_number = 0
    
    # Check if there are any remaining bytes that form an incomplete number
    if current_number != 0:
        raise ValueError("incomplete sequence")
    
    return decoded_numbers
