def label(colors):
    # Mapping of color bands to their corresponding values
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

    # Determine the number of zeros to add based on the third color
    num_zeros = color_map[colors[2]]

    # Calculate the final value in ohms
    value_in_ohms = main_value * (10 ** num_zeros)

    # Determine the appropriate metric prefix
    if value_in_ohms >= 1e9:
        value_str = f"{int(value_in_ohms / 1e9)} gigaohms"
    elif value_in_ohms >= 1e6:
        value_str = f"{int(value_in_ohms / 1e6)} megaohms"
    elif value_in_ohms >= 1e3:
        value_str = f"{int(value_in_ohms / 1e3)} kiloohms"
    else:
        value_str = f"{int(value_in_ohms)} ohms"

    return value_str
