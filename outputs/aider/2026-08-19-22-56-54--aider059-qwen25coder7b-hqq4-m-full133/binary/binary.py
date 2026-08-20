def parse_binary(binary_string):
    # Check if the input string is a valid binary string
    if not all(char in '01' for char in binary_string):
        raise ValueError(f"Invalid binary literal: {binary_string}")
    
    # Initialize the decimal value
    decimal_value = 0
    
    # Calculate the length of the binary string
    length = len(binary_string)
    
    # Iterate over each character in the binary string
    for i, char in enumerate(binary_string):
        # Convert the current character to an integer
        bit = int(char)
        
        # Calculate the power of 2 for the current position
        power = length - i - 1
        
        # Add the value of the current bit to the decimal value
        decimal_value += bit * (2 ** power)
    
    return decimal_value
