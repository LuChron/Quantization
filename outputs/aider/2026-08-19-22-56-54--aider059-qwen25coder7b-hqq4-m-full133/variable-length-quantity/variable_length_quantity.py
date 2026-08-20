def encode(numbers):
    encoded_bytes = []
    for number in numbers:
        if not (0 <= number < 0xFFFFFFFF):
            raise ValueError("Number out of range for 32-bit unsigned integer")
        
        while True:
            encoded_byte = number & 0x7F
            number >>= 7
            if number > 0:
                encoded_byte |= 0x80
            encoded_bytes.append(encoded_byte)
            if number == 0:
                break
    
    return bytes(encoded_bytes)


def decode(bytes_):
    decoded_numbers = []
    current_number = 0
    shift = 0
    
    for byte in bytes_:
        current_number |= (byte & 0x7F) << shift
        shift += 7
        if byte & 0x80 == 0:
            decoded_numbers.append(current_number)
            current_number = 0
            shift = 0
        elif shift >= 28:
            raise ValueError("Incomplete sequence")
    
    return decoded_numbers
