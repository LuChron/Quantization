def spiral_matrix(size):
    # Initialize an empty matrix of the given size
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
        if 0 <= next_row < size and 0 <= next_col < size and matrix[next_row][next_col] == 0:
            row, col = next_row, next_col
        else:
            # Change direction
            direction_index = (direction_index + 1) % 4
            row += directions[direction_index][0]
            col += directions[direction_index][1]
    
    return matrix
