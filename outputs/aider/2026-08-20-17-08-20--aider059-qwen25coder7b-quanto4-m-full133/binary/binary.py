def parse_binary(binary_string):
    # Check if the input string is a valid binary number
    if not all(char in '01' for char in binary_string):
        raise ValueError(f"Invalid binary literal: {binary_string}")
    
    # Initialize the decimal value
    decimal_value = 0
    
    # Calculate the decimal value
    for index, char in enumerate(reversed(binary_string)):
        decimal_value += int(char) * (2 ** index)
    
    return decimal_value
