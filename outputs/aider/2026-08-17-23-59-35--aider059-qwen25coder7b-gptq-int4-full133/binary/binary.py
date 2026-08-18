def parse_binary(binary_string):
    # Check if the input string is a valid binary literal
    if not all(char in '01' for char in binary_string):
        raise ValueError("Invalid binary literal: " + binary_string)
    
    # Initialize the decimal value
    decimal_value = 0
    
    # Calculate the length of the binary string
    length = len(binary_string)
    
    # Iterate over each character in the binary string
    for i, char in enumerate(binary_string):
        # Convert the current character to an integer and calculate its contribution to the decimal value
        decimal_value += int(char) * (2 ** (length - i - 1))
    
    return decimal_value
