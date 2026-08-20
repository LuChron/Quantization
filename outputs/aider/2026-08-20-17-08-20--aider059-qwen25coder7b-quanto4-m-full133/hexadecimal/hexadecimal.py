def hexa(hex_string):
    # Define the mapping of hexadecimal characters to their decimal values
    hex_map = {
        '0': 0, '1': 1, '2': 2, '3': 3, '4': 4,
        '5': 5, '6': 6, '7': 7, '8': 8, '9': 9,
        'A': 10, 'B': 11, 'C': 12, 'D': 13, 'E': 14, 'F': 15
    }
    
    # Initialize the decimal result
    decimal_result = 0
    
    # Iterate over each character in the hexadecimal string
    for i, char in enumerate(reversed(hex_string)):
        # Check if the character is a valid hexadecimal digit
        if char.upper() not in hex_map:
            raise ValueError("Invalid hexadecimal string")
        
        # Get the decimal value of the current character
        decimal_value = hex_map[char.upper()]
        
        # Add the value to the result after multiplying by 16^position
        decimal_result += decimal_value * (16 ** i)
    
    return decimal_result
