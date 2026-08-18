def parse_octal(digits):
    # Check if the input contains only valid octal digits (0-7)
    if not all(char.isdigit() and int(char) < 8 for char in digits):
        raise ValueError("Invalid octal number")
    
    decimal_value = 0
    length = len(digits)
    
    # Convert octal to decimal
    for i in range(length):
        decimal_value += int(digits[i]) * (8 ** (length - i - 1))
    
    return decimal_value
