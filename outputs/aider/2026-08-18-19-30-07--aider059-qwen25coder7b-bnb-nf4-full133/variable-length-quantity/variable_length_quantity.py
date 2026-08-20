def encode(numbers):
    encoded = []
    for number in numbers:
        if not (0 <= number <= 0xFFFFFFFF):
            raise ValueError("Number out of range for 32-bit unsigned integer")
        
        while number > 0x7F:
            encoded.append((number & 0x7F) | 0x80)
            number >>= 7
        
        encoded.append(number)
    
    return encoded


def decode(bytes_):
    decoded = []
    current_number = 0
    
    for byte in bytes_:
        current_number = (current_number << 7) | (byte & 0x7F)
        if byte & 0x80 == 0:
            decoded.append(current_number)
            current_number = 0
    
    if current_number != 0:
        raise ValueError("Incomplete sequence")
    
    return decoded
