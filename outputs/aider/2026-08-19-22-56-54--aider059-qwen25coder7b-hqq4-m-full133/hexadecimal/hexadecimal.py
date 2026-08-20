def hexa(hex_string):
    # Define the mapping from hexadecimal characters to their decimal values
    hex_to_dec = {
        '0': 0, '1': 1, '2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7,
        '8': 8, '9': 9, 'A': 10, 'B': 11, 'C': 12, 'D': 13, 'E': 14, 'F': 15,
        'a': 10, 'b': 11, 'c': 12, 'd': 13, 'e': 14, 'f': 15
    }

    # Check if the input string is empty
    if not hex_string:
        raise ValueError("Input string cannot be empty")

    # Initialize the decimal result
    decimal_value = 0

    # Iterate over each character in the hexadecimal string
    for i, char in enumerate(reversed(hex_string)):
        if char not in hex_to_dec:
            raise ValueError(f"Invalid character '{char}' in hexadecimal string")
        decimal_value += hex_to_dec[char] * (16 ** i)

    return decimal_value
