def hexa(hex_string):
    # Define the mapping from hexadecimal characters to their decimal values
    hex_to_dec = {
        '0': 0, '1': 1, '2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7,
        '8': 8, '9': 9, 'A': 10, 'B': 11, 'C': 12, 'D': 13, 'E': 14, 'F': 15
    }

    # Initialize the result to 0
    decimal_value = 0

    # Iterate over each character in the hexadecimal string
    for char in hex_string.upper():
        if char in hex_to_dec:
            # Convert the character to its decimal equivalent
            dec_value = hex_to_dec[char]
            # Update the result by adding the contribution of the current digit
            decimal_value = decimal_value * 16 + dec_value
        else:
            # If the character is not a valid hexadecimal digit, raise an error
            raise ValueError("Invalid hexadecimal string")

    return decimal_value
