def resistor_label(colors):
    # Mapping of color names to their respective values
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

    tolerance_map = {
        'grey': '±0.05%',
        'violet': '±0.1%',
        'blue': '±0.25%',
        'green': '±0.5%',
        'brown': '±1%',
        'red': '±2%',
        'gold': '±5%',
        'silver': '±10%'
    }

    # Extract the relevant colors based on the number of bands
    if len(colors) == 1:
        value = color_map[colors[0]]
        return f"{value} ohms"
    elif len(colors) == 4:
        multiplier_index = color_map[colors[2]]
        value = int(str(color_map[colors[0]]) + str(color_map[colors[1]])) * (10 ** multiplier_index)
        tolerance = tolerance_map[colors[3]]
    elif len(colors) == 5:
        multiplier_index = color_map[colors[3]]
        value = int(str(color_map[colors[0]]) + str(color_map[colors[1]]) + str(color_map[colors[2]])) * (10 ** multiplier_index)
        tolerance = tolerance_map[colors[4]]

    # Convert value to appropriate unit
    if value >= 1_000_000:
        value /= 1_000_000
        unit = 'megaohms'
    elif value >= 1_000:
        value /= 1_000
        unit = 'kiloohms'
    else:
        unit = 'ohms'

    # Format the value to remove trailing zeros after the decimal point
    formatted_value = "{:.2f}".format(value).rstrip('0').rstrip('.') if '.' in "{:.2f}".format(value) else "{:.2f}".format(value)

    return f"{formatted_value} {unit} {tolerance}"
