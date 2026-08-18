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
        'white': 9,
        'gold': -1,
        'silver': -2
    }

    tolerance_map = {
        'grey': 0.05,
        'violet': 0.1,
        'blue': 0.25,
        'green': 0.5,
        'brown': 1,
        'red': 2,
        'gold': 5,
        'silver': 10
    }

    if len(colors) == 1:
        return f"{color_map[colors[0]]} ohms"
    
    significant_digits = [color_map[color] for color in colors[:3]]
    multiplier_index = color_map[colors[3]]
    tolerance_index = color_map[colors[-1]]

    value = int(''.join(map(str, significant_digits)))
    multiplier = 10 ** multiplier_index
    tolerance = tolerance_map[tolerance_index]

    result = value * multiplier
    
    if result >= 1_000_000:
        result /= 1_000_000
        unit = "megaohms"
    elif result >= 1_000:
        result /= 1_000
        unit = "kiloohms"
    else:
        unit = "ohms"

    return f"{result:.2f} {unit} ±{tolerance:.2%}"
