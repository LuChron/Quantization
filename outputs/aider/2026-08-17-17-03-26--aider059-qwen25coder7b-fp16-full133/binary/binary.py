def parse_binary(binary_string):
    # Validate the input
    if not all(char in '01' for char in binary_string):
        raise ValueError(f"Invalid binary literal: {binary_string}")
    
    # Initialize the decimal value
    decimal_value = 0
    
    # Calculate the length of the binary string
    length = len(binary_string)
    
    # Iterate over each character in the binary string
    for i, char in enumerate(reversed(binary_string)):
        # Convert the character to an integer and calculate its contribution to the decimal value
        decimal_value += int(char) * (2 ** i)
    
    return decimal_value
