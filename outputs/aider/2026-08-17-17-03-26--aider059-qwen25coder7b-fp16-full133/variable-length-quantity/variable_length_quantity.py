def encode(numbers):
    encoded_bytes = []
    for number in numbers:
        if not (0 <= number <= 0xFFFFFFFF):
            raise ValueError("Number out of range for 32-bit unsigned integer")
        
        bytes_ = []
        while True:
            byte = number & 0x7F
            number >>= 7
            if number > 0:
                byte |= 0x80
            bytes_.append(byte)
            if number == 0:
                break
        
        # Reverse the list to get the correct order and append to encoded_bytes
        encoded_bytes.extend(reversed(bytes_))
    
    return encoded_bytes


def decode(bytes_):
    decoded_numbers = []
    current_number = 0
    shift = 0
    
    for byte in bytes_:
        current_number |= (byte & 0x7F) << shift
        shift += 7
        
        if (byte & 0x80) == 0:
            decoded_numbers.append(current_number)
            current_number = 0
            shift = 0
    
    if shift != 0:
        raise ValueError("incomplete sequence")
    
    return decoded_numbers
