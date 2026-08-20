def encode(message, rails):
    if rails <= 1:
        return message
    
    # Create a list of strings to hold each rail
    rail = ['' for _ in range(rails)]
    
    # Variables to track the current rail and direction
    rail_index = 0
    direction = 1  # 1 for down, -1 for up
    
    # Distribute characters into rails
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
    
    # Calculate the length of each rail
    rail_length = [0] * rails
    rail_index = 0
    direction = 1
    
    for char in encoded_message:
        rail_length[rail_index] += 1
        rail_index += direction
        if rail_index == 0 or rail_index == rails - 1:
            direction *= -1
    
    # Create a list of strings to hold each rail
    rail = ['' for _ in range(rails)]
    index = 0
    
    for i in range(rails):
        rail[i] = encoded_message[index:index + rail_length[i]]
        index += rail_length[i]
    
    # Decode the message by reading the rails in zig-zag order
    decoded_message = []
    rail_index = 0
    direction = 1
    
    while len(''.join(decoded_message)) < len(encoded_message):
        decoded_message.append(rail[rail_index][0])
        rail[rail_index] = rail[rail_index][1:]
        
        rail_index += direction
        if rail_index == 0 or rail_index == rails - 1:
            direction *= -1
    
    return ''.join(decoded_message)
