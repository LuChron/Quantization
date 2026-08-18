def label(colors):
    # Mapping of color names to their corresponding values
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

    # Extract the main value from the first two colors
    main_value = color_map[colors[0]] * 10 + color_map[colors[1]]

    # Determine the number of zeros based on the third color
    num_zeros = color_map[colors[2]]

    # Calculate the final value
    value = main_value * (10 ** num_zeros)

    # Determine the appropriate metric prefix
    if value >= 1_000_000_000:
        value /= 1_000_000_000
        suffix = 'giga'
    elif value >= 1_000_000:
        value /= 1_000_000
        suffix = 'mega'
    elif value >= 1_000:
        value /= 1_000
        suffix = 'kilo'
    else:
        suffix = ''

    # Format the result
    if value.is_integer():
        value = int(value)

    # Return the formatted result
    return f"{value} {suffix}ohms"
