def largest_product(series, size):
    # Validate the input parameters
    if size > len(series):
        raise ValueError("span must be smaller than string length")
    if size < 0:
        raise ValueError("span must not be negative")
    if not series.isdigit():
        raise ValueError("digits input must only contain digits")
    
    # Initialize the maximum product to a very small number
    max_product = float('-inf')
    
    # Iterate over the series to find the largest product
    for i in range(len(series) - size + 1):
        current_product = 1
        for j in range(size):
            current_product *= int(series[i + j])
        if current_product > max_product:
            max_product = current_product
    
    return max_product
