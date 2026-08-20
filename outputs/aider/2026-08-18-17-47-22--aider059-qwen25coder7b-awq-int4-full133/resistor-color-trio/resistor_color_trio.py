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

    # Extract the values of the three colors
    multiplier = color_map[colors[2]]
    main_value = color_map[colors[0]] * 10 + color_map[colors[1]]

    # Calculate the final value
    final_value = main_value * (10 ** multiplier)

    # Determine the appropriate metric prefix
    if final_value >= 1000:
        if final_value >= 1e9:
            final_value /= 1e9
            suffix = 'giga'
        elif final_value >= 1e6:
            final_value /= 1e6
            suffix = 'mega'
        elif final_value >= 1e3:
            final_value /= 1e3
            suffix = 'kilo'
        else:
            suffix = ''
    else:
        suffix = ''

    # Format the result
    if final_value.is_integer():
        final_value = int(final_value)

    # Return the formatted result
    return f"{final_value} {suffix}ohms"
