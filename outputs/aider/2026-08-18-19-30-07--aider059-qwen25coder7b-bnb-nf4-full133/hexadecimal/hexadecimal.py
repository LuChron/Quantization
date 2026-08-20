def hexa(hex_string):
    # Define the mapping from hexadecimal characters to their decimal values
    hex_map = {
        '0': 0, '1': 1, '2': 2, '3': 3, '4': 4,
        '5': 5, '6': 6, '7': 7, '8': 8, '9': 9,
        'A': 10, 'B': 11, 'C': 12, 'D': 13, 'E': 14, 'F': 15
    }

    # Initialize the decimal result
    decimal_result = 0

    # Iterate over the hexadecimal string in reverse order
    for i, char in enumerate(reversed(hex_string)):
        if char.upper() not in hex_map:
            raise ValueError("Invalid hexadecimal string")
        
        # Convert the character to its decimal value
        decimal_value = hex_map[char.upper()]
        
        # Add the value to the result
        decimal_result += decimal_value * (16 ** i)

    return decimal_result
