def encode(numbers):
    encoded_bytes = []
    for number in numbers:
        if not (0 <= number <= 0xFFFFFFFF):
            raise ValueError("Number out of range for 32-bit unsigned integer")
        
        if number < 128:
            encoded_bytes.append(number)
        else:
            while number > 0:
                byte = number & 0x7F
                number >>= 7
                if number > 0:
                    byte |= 0x80
                encoded_bytes.append(byte)
    
    return encoded_bytes


def decode(bytes_):
    decoded_numbers = []
    current_number = 0
    
    for byte in bytes_:
        current_number = (current_number << 7) | (byte & 0x7F)
        if byte & 0x80 == 0:
            decoded_numbers.append(current_number)
            current_number = 0
    
    if current_number != 0:
        raise ValueError("incomplete sequence")
    
    return decoded_numbers
