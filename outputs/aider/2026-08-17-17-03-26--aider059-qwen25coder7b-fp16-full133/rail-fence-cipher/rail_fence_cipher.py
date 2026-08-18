def encode(message, rails):
    if rails <= 1:
        return message
    
    # Initialize the list of strings for each rail
    rail = [''] * rails
    
    # Track the current rail and direction
    rail_index = 0
    direction = 1  # 1 for down, -1 for up
    
    # Distribute the characters into the rails
    for char in message:
        rail[rail_index] += char
        rail_index += direction
        
        # Change direction at the top or bottom rail
        if rail_index == 0 or rail_index == rails - 1:
            direction *= -1
    
    # Concatenate all rails to get the encoded message
    return ''.join(rail)


def decode(encoded_message, rails):
    if rails <= 1:
        return encoded_message
    
    # Length of the encoded message
    length = len(encoded_message)
    
    # Initialize the list of strings for each rail
    rail = [''] * rails
    
    # Calculate the length of each rail
    rail_length = [0] * rails
    for i in range(length):
        rail_index = i % (rails * 2 - 2)
        if rail_index < rails:
            rail_length[rail_index] += 1
    
    # Fill the rails according to the zig-zag pattern
    index = 0
    for i in range(rails):
        rail[i] = encoded_message[index:index + rail_length[i]]
        index += rail_length[i]
    
    # Reconstruct the message by reading off the rails
    decoded_message = []
    rail_index = 0
    direction = 1
    
    while len(''.join(decoded_message)) < length:
        if rail[rail_index]:
            decoded_message.append(rail[rail_index][0])
            rail[rail_index] = rail[rail_index][1:]
        
        rail_index += direction
        
        # Change direction at the top or bottom rail
        if rail_index == 0 or rail_index == rails - 1:
            direction *= -1
    
    return ''.join(decoded_message)
