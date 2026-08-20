def commands(binary_str):
    # Convert binary string to integer
    num = int(binary_str, 2)
    
    # Define the actions based on the binary representation
    actions = ["wink", "double blink", "close your eyes", "jump"]
    
    # Extract the actions
    result = [action for i, action in enumerate(reversed(actions)) if num & (1 << i)]
    
    # Reverse the actions if the fifth bit is not set
    if not (num & (1 << 4)):
        result.reverse()
    
    return result
