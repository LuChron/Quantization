def rebase(input_base, digits, output_base):
    # Validate input base
    if input_base < 2:
        raise ValueError("input base must be >= 2")
    
    # Validate output base
    if output_base < 2:
        raise ValueError("output base must be >= 2")
    
    # Validate input digits
    for digit in digits:
        if digit < 0 or digit >= input_base:
            raise ValueError("all digits must satisfy 0 <= d < input base")
    
    # Convert input digits to decimal
    decimal_number = sum(digit * (input_base ** power) for power, digit in enumerate(reversed(digits)))
    
    # Handle edge case for zero
    if decimal_number == 0:
        return [0]
    
    # Convert decimal to output base
    result_digits = []
    while decimal_number > 0:
        result_digits.append(decimal_number % output_base)
        decimal_number //= output_base
    
    # Reverse the result to get the correct order
    return result_digits[::-1]
