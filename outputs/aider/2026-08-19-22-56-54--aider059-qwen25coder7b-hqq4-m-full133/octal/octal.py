def parse_octal(digits):
    # Check if the input contains only valid octal digits (0-7)
    if not all(char in '01234567' for char in digits):
        raise ValueError("Invalid octal number")
    
    decimal_value = 0
    length = len(digits)
    
    # Convert octal to decimal
    for i, digit in enumerate(digits):
        decimal_value += int(digit) * (8 ** (length - i - 1))
    
    return decimal_value
