def value(colors):
    # Define the mapping of color names to their numerical values
    color_map = {
        'black': 0,
        'brown': 1,
        'red': 2,
        'orange': 3,
        'yellow': 4,
        'green': 5,
        'blue': 6,
        'violet': 7,
        'grey': 8,
        'white': 9
    }
    
    # Get the numerical values of the first two colors
    first_digit = color_map[colors[0]]
    second_digit = color_map[colors[1]]
    
    # Concatenate the two digits to form a two-digit number
    result = first_digit * 10 + second_digit
    
    return result
