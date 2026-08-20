def encode(message, rails):
    if rails <= 1:
        return message
    
    # Initialize the rail fence
    rail_fence = [''] * rails
    direction = 1  # 1 for down, -1 for up
    rail_index = 0
    
    for char in message:
        rail_fence[rail_index] += char
        rail_index += direction
        
        # Change direction if we hit the top or bottom rail
        if rail_index == 0 or rail_index == rails - 1:
            direction *= -1
    
    # Concatenate all rails to get the encoded message
    encoded_message = ''.join(rail_fence)
    return encoded_message


def decode(encoded_message, rails):
    if rails <= 1:
        return encoded_message
    
    # Initialize the rail fence
    rail_fence = [''] * rails
    direction = 1  # 1 for down, -1 for up
    rail_index = 0
    
    # Calculate the length of each rail
    rail_lengths = [0] * rails
    for char in encoded_message:
        rail_lengths[rail_index] += 1
        rail_index += direction
        
        # Change direction if we hit the top or bottom rail
        if rail_index == 0 or rail_index == rails - 1:
            direction *= -1
    
    # Create the grid for the encoded message
    grid = [[' ' for _ in range(len(encoded_message))] for _ in range(rails)]
    index = 0
    
    for i in range(rails):
        for j in range(rail_lengths[i]):
            grid[i][j] = encoded_message[index]
            index += 1
    
    # Read the message off row by row to get the decoded string
    decoded_message = []
    rail_index = 0
    direction = 1
    
    for _ in range(len(encoded_message)):
        decoded_message.append(grid[rail_index].pop(0))
        rail_index += direction
        
        # Change direction if we hit the top or bottom rail
        if rail_index == 0 or rail_index == rails - 1:
            direction *= -1
    
    return ''.join(decoded_message)
