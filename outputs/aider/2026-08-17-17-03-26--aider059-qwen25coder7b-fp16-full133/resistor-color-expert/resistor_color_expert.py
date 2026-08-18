def resistor_label(colors):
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

    def format_value(value):
        if value < 1:
            return f"{value:.2f}"
        elif value >= 1_000_000:
            return f"{value / 1_000_000:.2f} megaohms"
        elif value >= 1_000:
            return f"{value / 1_000:.2f} kiloohms"
        else:
            return f"{value} ohms"

    if len(colors) == 1:
        return format_value(color_map[colors[0]])
    elif len(colors) == 2:
        return format_value(color_map[colors[0]] * 10 ** color_map[colors[1]])
    elif len(colors) == 3:
        value = color_map[colors[0]] * 10 + color_map[colors[1]]
        multiplier = 10 ** color_map[colors[2]]
        result = value * multiplier
        return format_value(result)
    elif len(colors) == 4:
        value = color_map[colors[0]] * 10 + color_map[colors[1]]
        multiplier = 10 ** color_map[colors[2]]
        tolerance = tolerance_map[colors[3]]
        result = value * multiplier
        return f"{format_value(result)} {tolerance}"
    elif len(colors) == 5:
        value = color_map[colors[0]] * 100 + color_map[colors[1]] * 10 + color_map[colors[2]]
        multiplier = 10 ** color_map[colors[3]]
        tolerance = tolerance_map[colors[4]]
        result = value * multiplier
        return f"{format_value(result)} {tolerance}"
    else:
        raise ValueError("Invalid number of colors")
