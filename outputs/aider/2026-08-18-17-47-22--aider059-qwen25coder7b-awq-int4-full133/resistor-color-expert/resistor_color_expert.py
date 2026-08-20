def resistor_label(colors):
    # Mapping of color codes to their respective values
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
        'grey': 0.05,
        'violet': 0.1,
        'blue': 0.25,
        'green': 0.5,
        'brown': 1,
        'red': 2,
        'gold': 5,
        'silver': 10
    }
    
    # Handle one-band resistors
    if len(colors) == 1:
        return "0 ohms"
    
    # Extract the relevant colors
    value1 = color_map[colors[0]]
    value2 = color_map[colors[1]]
    multiplier = 10 ** color_map[colors[2]]
    tolerance = tolerance_map[colors[-1]] if len(colors) > 3 else None
    
    # Calculate the resistance value
    resistance_value = (value1 * 10 + value2) * multiplier
    
    # Determine the unit
    if resistance_value >= 1_000_000:
        resistance_value /= 1_000_000
        unit = 'megaohms'
    elif resistance_value >= 1_000:
        resistance_value /= 1_000
        unit = 'kiloohms'
    else:
        unit = 'ohms'
    
    # Format the output string
    if tolerance is not None:
        tolerance_str = f"±{tolerance:.1f}%"
    else:
        tolerance_str = ""
    
    return f"{resistance_value:.2f} {unit} {tolerance_str}"
