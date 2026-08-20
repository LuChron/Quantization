def largest_product(series, size):
    # Check if the span is less than the length of the series
    if size > len(series):
        raise ValueError("span must be smaller than string length")
    
    # Check if the span is not negative
    if size < 0:
        raise ValueError("span must not be negative")
    
    # Check if the series includes non-number input
    if not series.isdigit():
        raise ValueError("digits input must only contain digits")
    
    max_product = 0
    
    # Iterate over the series to find the largest product
    for i in range(len(series) - size + 1):
        product = 1
        for j in range(size):
            product *= int(series[i + j])
        if product > max_product:
            max_product = product
    
    return max_product
