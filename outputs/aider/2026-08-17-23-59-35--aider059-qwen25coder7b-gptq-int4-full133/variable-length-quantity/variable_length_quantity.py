def encode(numbers):
    encoded_bytes = []
    for number in numbers:
        if not isinstance(number, int) or number < 0 or number > 0xFFFFFFFF:
            raise ValueError("Invalid number for encoding")
        
        bytes_ = []
        while True:
            byte = number & 0x7F
            number >>= 7
            if number != 0:
                byte |= 0x80
            bytes_.append(byte)
            if number == 0:
                break
        
        # Reverse the list to get the correct order
        bytes_.reverse()
        encoded_bytes.extend(bytes_)
    
    return bytes(encoded_bytes)


def decode(bytes_):
    decoded_numbers = []
    current_number = 0
    shift = 0
    
    for byte in bytes_:
        if not isinstance(byte, int) or byte < 0 or byte > 0xFF:
            raise ValueError("Invalid byte for decoding")
        
        current_number |= (byte & 0x7F) << shift
        shift += 7
        
        if (byte & 0x80) == 0:
            decoded_numbers.append(current_number)
            current_number = 0
            shift = 0
    
    if shift != 0:
        raise ValueError("Incomplete sequence")
    
    return decoded_numbers
