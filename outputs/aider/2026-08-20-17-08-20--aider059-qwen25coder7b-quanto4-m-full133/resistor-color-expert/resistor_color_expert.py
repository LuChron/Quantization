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
        'red': '±2%'
    }
    
    if len(colors) == 1:
        return f"{int(color_map[colors[0]])} ohms"
    elif len(colors) == 2:
        value = color_map[colors[0]] * 10 + color_map[colors[1]]
        return f"{int(value)} ohms"
    elif len(colors) == 3:
        value = color_map[colors[0]] * 100 + color_map[colors[1]] * 10 + color_map[colors[2]]
        return f"{int(value)} ohms"
    elif len(colors) == 4:
        multiplier = 10 ** color_map[colors[2]]
        value = (color_map[colors[0]] * 10 + color_map[colors[1]]) * multiplier
        tolerance = tolerance_map.get(colors[3], '')
        if value >= 1000000:
            value /= 1000000
            return f"{int(value)} megaohms {tolerance}"
        elif value >= 1000:
            value /= 1000
            return f"{int(value)} kiloohms {tolerance}"
        else:
            return f"{int(value)} ohms {tolerance}"
    elif len(colors) == 5:
        multiplier = 10 ** color_map[colors[3]]
        value = (color_map[colors[0]] * 100 + color_map[colors[1]] * 10 + color_map[colors[2]]) * multiplier
        tolerance = tolerance_map.get(colors[4], '')
        if value >= 1000000:
            value /= 1000000
            return f"{int(value)} megaohms {tolerance}"
        elif value >= 1000:
            value /= 1000
            return f"{int(value)} kiloohms {tolerance}"
        else:
            return f"{int(value)} ohms {tolerance}"
    else:
        raise ValueError("Invalid number of colors")
