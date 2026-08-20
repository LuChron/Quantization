def encode(message, rails):
    if rails == 1:
        return message
    
    # Initialize the list of strings for each rail
    rail_fence = [''] * rails
    
    # Track the current rail and direction
    rail = 0
    direction = 1  # 1 for down, -1 for up
    
    for char in message:
        rail_fence[rail] += char
        
        # Change direction at the top or bottom rail
        if rail == 0 or rail == rails - 1:
            direction *= -1
        
        rail += direction
    
    # Concatenate all rails to get the encoded message
    return ''.join(rail_fence)


def decode(encoded_message, rails):
    if rails == 1:
        return encoded_message
    
    # Length of the encoded message
    length = len(encoded_message)
    
    # Initialize the list of strings for each rail
    rail_fence = [''] * rails
    
    # Calculate the length of each rail
    rail_lengths = [0] * rails
    for i in range(length):
        rail_lengths[i % rails] += 1
    
    # Fill the rail_fence with characters from the encoded message
    index = 0
    for i in range(rails):
        rail_fence[i] = encoded_message[index:index + rail_lengths[i]]
        index += rail_lengths[i]
    
    # Initialize the result string
    decoded_message = ''
    
    # Track the current rail and direction
    rail = 0
    direction = 1  # 1 for down, -1 for up
    
    while rail < rails:
        if rail_fence[rail]:
            decoded_message += rail_fence[rail][0]
            rail_fence[rail] = rail_fence[rail][1:]
        
        # Change direction at the top or bottom rail
        if rail == 0 or rail == rails - 1:
            direction *= -1
        
        rail += direction
    
    return decoded_message
