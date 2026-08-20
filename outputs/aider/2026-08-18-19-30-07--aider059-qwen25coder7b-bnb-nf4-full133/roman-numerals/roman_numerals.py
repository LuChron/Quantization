def roman(number):
    # Define the Roman numeral mappings
    val = [
        (1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),
        (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'),
        (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')
    ]
    
    # Initialize the result string
    result = ''
    
    # Iterate over the value-symbol pairs
    for v, s in val:
        # While the current value can still be subtracted from the number
        while number >= v:
            # Append the symbol to the result
            result += s
            # Subtract the value from the number
            number -= v
    
    return result
