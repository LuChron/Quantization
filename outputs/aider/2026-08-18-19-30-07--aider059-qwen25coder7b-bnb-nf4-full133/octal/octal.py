def parse_octal(digits):
    # Check if the input contains only valid octal digits
    if not all(char in '01234567' for char in digits):
        raise ValueError("Invalid octal number")
    
    decimal_value = 0
    length = len(digits)
    
    # Convert octal to decimal
    for i in range(length):
        digit = int(digits[length - 1 - i])
        decimal_value += digit * (8 ** i)
    
    return decimal_value
