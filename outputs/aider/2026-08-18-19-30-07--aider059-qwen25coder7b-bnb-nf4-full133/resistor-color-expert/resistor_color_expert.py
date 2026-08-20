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
        'gold': 0.1,
        'silver': 0.01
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

    if len(colors) == 1:
        return f"{int(color_map[colors[0]])} ohms"
    
    if len(colors) == 4:
        value = int(str(color_map[colors[0]]) + str(color_map[colors[1]]))
        multiplier = 10 ** color_map[colors[2]]
        tolerance = tolerance_map[colors[3]]
        result = value * multiplier
        if result >= 1000000:
            result /= 1000000
            return f"{int(result)} megaohms {tolerance}"
        elif result >= 1000:
            result /= 1000
            return f"{int(result)} kiloohms {tolerance}"
        else:
            return f"{int(result)} ohms {tolerance}"
    
    if len(colors) == 5:
        value = int(str(color_map[colors[0]]) + str(color_map[colors[1]]) + str(color_map[colors[2]]))
        multiplier = 10 ** color_map[colors[3]]
        tolerance = tolerance_map[colors[4]]
        result = value * multiplier
        if result >= 1000000:
            result /= 1000000
            return f"{int(result)} megaohms {tolerance}"
        elif result >= 1000:
            result /= 1000
            return f"{int(result)} kiloohms {tolerance}"
        else:
            return f"{int(result)} ohms {tolerance}"

# Example usage:
print(resistor_label(["orange", "orange", "black", "green"]))  # Output: "33 ohms ±0.5%"
print(resistor_label(["orange", "orange", "orange", "grey"]))  # Output: "33 kiloohms ±0.05%"
print(resistor_label(["orange", "red", "orange", "blue", "violet"]))  # Output: "323 megaohms ±0.10"
