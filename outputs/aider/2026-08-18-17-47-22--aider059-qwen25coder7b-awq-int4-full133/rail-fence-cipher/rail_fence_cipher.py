def encode(message, rails):
    if rails <= 1:
        return message
    
    # Initialize the list of strings for each rail
    rail = ['' for _ in range(rails)]
    
    # Variables to track the current rail and direction
    current_rail = 0
    going_down = False
    
    # Distribute the characters in the zig-zag pattern
    for char in message:
        rail[current_rail] += char
        if current_rail == 0 or current_rail == rails - 1:
            going_down = not going_down
        current_rail += 1 if going_down else -1
    
    # Join all rails to get the encoded message
    return ''.join(rail)


def decode(encoded_message, rails):
    if rails <= 1:
        return encoded_message
    
    # Initialize the list of lists for each rail
    rail = [[] for _ in range(rails)]
    
    # Calculate the length of each rail
    length = len(encoded_message)
    cycle_len = 2 * (rails - 1)
    
    # Distribute the characters in the zig-zag pattern
    for i in range(length):
        rail[i % cycle_len].append(encoded_message[i])
    
    # Reconstruct the message by reading off the rails
    decoded_message = []
    current_rail = 0
    going_down = False
    
    for i in range(length):
        decoded_message.append(rail[current_rail].pop(0))
        if current_rail == 0 or current_rail == rails - 1:
            going_down = not going_down
        current_rail += 1 if going_down else -1
    
    return ''.join(decoded_message)
