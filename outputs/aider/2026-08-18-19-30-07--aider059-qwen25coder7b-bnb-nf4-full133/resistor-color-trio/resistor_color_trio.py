def label(colors):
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

    # Determine the appropriate suffix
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

    # Format the value without trailing zeros and decimal point if it's an integer
    formatted_value = str(value).rstrip('0').rstrip('.') if '.' in str(value) else str(value)

    return f"{formatted_value} {suffix}ohms"
