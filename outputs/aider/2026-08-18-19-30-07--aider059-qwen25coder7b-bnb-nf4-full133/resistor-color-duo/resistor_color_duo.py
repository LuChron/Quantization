def value(colors):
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
    
    # Get the first two colors and their corresponding values
    first_digit = color_map.get(colors[0], 0)
    second_digit = color_map.get(colors[1], 0)
    
    # Construct the two-digit number
    result = first_digit * 10 + second_digit
    
    return result
