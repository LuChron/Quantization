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
    
    # Extract the first two colors from the input list
    first_color = colors[0]
    second_color = colors[1]
    
    # Get the numerical values of the first two colors
    first_value = color_map[first_color]
    second_value = color_map[second_color]
    
    # Combine the values to form a two-digit number
    result = first_value * 10 + second_value
    
    return result
