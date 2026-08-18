def spiral_matrix(size):
    if size <= 0:
        return []

    # Initialize the matrix with zeros
    matrix = [[0] * size for _ in range(size)]
    
    # Directions: right, down, left, up
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    row, col = 0, 0
    direction_index = 0
    
    for num in range(1, size * size + 1):
        matrix[row][col] = num
        
        # Calculate the next position
        next_row = row + directions[direction_index][0]
        next_col = col + directions[direction_index][1]
        
        # Check if the next position is out of bounds or already filled
        if (next_row < 0 or next_row >= size or next_col < 0 or next_col >= size or matrix[next_row][next_col] != 0):
            # Change direction
            direction_index = (direction_index + 1) % 4
        
        # Move to the next position
        row += directions[direction_index][0]
        col += directions[direction_index][1]
    
    return matrix
