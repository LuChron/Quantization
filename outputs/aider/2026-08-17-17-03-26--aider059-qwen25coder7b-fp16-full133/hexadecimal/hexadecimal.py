def hexa(hex_string):
    # Define the mapping from hexadecimal characters to their decimal values
    hex_to_dec = {
        '0': 0, '1': 1, '2': 2, '3': 3, '4': 4,
        '5': 5, '6': 6, '7': 7, '8': 8, '9': 9,
        'A': 10, 'B': 11, 'C': 12, 'D': 13, 'E': 14, 'F': 15
    }

    # Initialize the decimal result
    decimal_value = 0

    # Iterate over each character in the hexadecimal string
    for i, char in enumerate(reversed(hex_string)):
        if char.upper() not in hex_to_dec:
            raise ValueError("Invalid hexadecimal string")
        
        # Convert the character to its decimal equivalent
        dec_value = hex_to_dec[char.upper()]
        
        # Calculate the contribution of this digit to the total decimal value
        decimal_value += dec_value * (16 ** i)

    return decimal_value
