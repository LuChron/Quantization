def encode(message, rails):
    if rails == 1:
        return message
    
    # Initialize rails
    rail_fence = [''] * rails
    
    # Track the current rail and direction
    rail = 0
    direction = 1  # 1 for down, -1 for up
    
    for char in message:
        rail_fence[rail] += char
        
        # Change direction at the top or bottom rail
        if rail == 0 or rail == rails - 1:
            direction *= -1
        
        # Move to the next rail
        rail += direction
    
    # Join all rails to form the encoded message
    return ''.join(rail_fence)


def decode(encoded_message, rails):
    if rails == 1:
        return encoded_message
    
    # Initialize rails
    rail_fence = [''] * rails
    
    # Calculate the length of each rail
    rail_lengths = [0] * rails
    rail = 0
    direction = 1
    
    for char in encoded_message:
        rail_lengths[rail] += 1
        rail += direction
        
        if rail == 0 or rail == rails - 1:
            direction *= -1
    
    # Fill the rails
    index = 0
    for i in range(rails):
        rail_fence[i] = encoded_message[index:index + rail_lengths[i]]
        index += rail_lengths[i]
    
    # Initialize the decoded message
    decoded_message = []
    rail = 0
    direction = 1
    
    for _ in range(len(encoded_message)):
        if rail_fence[rail]:
            decoded_message.append(rail_fence[rail][0])
            rail_fence[rail] = rail_fence[rail][1:]
        
        # Change direction at the top or bottom rail
        if rail == 0 or rail == rails - 1:
            direction *= -1
        
        # Move to the next rail
        rail += direction
    
    return ''.join(decoded_message)
