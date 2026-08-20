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

    # Get the values for the three colors
    first_value = color_map[colors[0]]
    second_value = color_map[colors[1]]
    zero_count = color_map[colors[2]]

    # Calculate the main value
    main_value = first_value * 10 + second_value

    # Calculate the total value in ohms
    total_value = main_value * (10 ** zero_count)

    # Determine the appropriate suffix
    if total_value >= 1000:
        total_value /= 1000
        suffix = 'kilo'
    elif total_value >= 1000000:
        total_value /= 1000000
        suffix = 'mega'
    elif total_value >= 1000000000:
        total_value /= 1000000000
        suffix = 'giga'
    else:
        suffix = ''

    # Format the result
    if total_value.is_integer():
        total_value = int(total_value)

    # Return the formatted result
    return f"{total_value} {suffix}ohms"
