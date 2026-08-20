def parse_octal(digits):
    # Check if all characters in the input are valid octal digits
    if not all(char in '01234567' for char in digits):
        raise ValueError("Invalid octal number")
    
    # Initialize the decimal value
    decimal_value = 0
    
    # Calculate the length of the input string
    length = len(digits)
    
    # Iterate over each character in the input string
    for i, char in enumerate(digits):
        # Convert the current character to an integer
        digit = int(char)
        
        # Calculate the power of 8 based on the position of the digit
        power = length - i - 1
        
        # Add the contribution of the current digit to the decimal value
        decimal_value += digit * (8 ** power)
    
    return decimal_value
