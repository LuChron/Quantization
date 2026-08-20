def parse_binary(binary_string):
    # Check if the input string is a valid binary literal
    if not all(char in '01' for char in binary_string):
        raise ValueError(f"Invalid binary literal: {binary_string}")
    
    decimal_value = 0
    length = len(binary_string)
    
    # Convert binary to decimal
    for i in range(length):
        digit = int(binary_string[length - 1 - i])
        decimal_value += digit * (2 ** i)
    
    return decimal_value
