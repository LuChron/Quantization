def commands(binary_str):
    # Convert binary string to integer
    num = int(binary_str, 2)
    
    # Define the actions based on the binary representation
    actions = [
        "wink",
        "double blink",
        "close your eyes",
        "jump"
    ]
    
    # Extract actions based on the binary digits
    result = [action for i, action in enumerate(actions) if num & (1 << i)]
    
    return result
