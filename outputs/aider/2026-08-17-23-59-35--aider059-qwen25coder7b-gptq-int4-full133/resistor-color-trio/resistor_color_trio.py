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

    # Get the values for the first two colors
    significant_digit1 = color_map[colors[0]]
    significant_digit2 = color_map[colors[1]]

    # Get the multiplier for the third color
    multiplier = 10 ** color_map[colors[2]]

    # Calculate the final value
    value = (significant_digit1 * 10 + significant_digit2) * multiplier

    # Determine the appropriate metric prefix
    suffixes = ['', 'kilo', 'mega', 'giga']
    power = 0
    while value >= 1000:
        value /= 1000
        power += 1

    suffix = suffixes[power]

    return f"{int(value)} {suffix}ohms"
