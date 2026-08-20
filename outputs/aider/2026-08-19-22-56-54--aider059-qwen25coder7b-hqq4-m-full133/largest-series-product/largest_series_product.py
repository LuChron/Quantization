def largest_product(series, size):
    # Check if the span is negative
    if size < 0:
        raise ValueError("span must not be negative")
    
    # Check if the span is greater than the length of the series
    if size > len(series):
        raise ValueError("span must be smaller than string length")
    
    # Check if the series contains only digits
    if not series.isdigit():
        raise ValueError("digits input must only contain digits")
    
    # Convert the series into a list of integers
    digits = [int(digit) for digit in series]
    
    # Initialize the maximum product to a very small number
    max_product = float('-inf')
    
    # Iterate over the series to find the largest product
    for i in range(len(digits) - size + 1):
        current_product = 1
        for j in range(size):
            current_product *= digits[i + j]
        max_product = max(max_product, current_product)
    
    return max_product
