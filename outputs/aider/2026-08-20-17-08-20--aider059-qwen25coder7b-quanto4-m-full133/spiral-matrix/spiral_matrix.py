def spiral_matrix(size):
    if size <= 0:
        return []

    # Initialize an empty matrix
    matrix = [[None] * size for _ in range(size)]

    # Define the directions: right, down, left, up
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    direction_index = 0

    # Start at the top-left corner
    row, col = 0, 0

    for num in range(1, size * size + 1):
        matrix[row][col] = num

        # Calculate the next position
        next_row = row + directions[direction_index][0]
        next_col = col + directions[direction_index][1]

        # Check if the next position is out of bounds or already filled
        if (next_row < 0 or next_row >= size or next_col < 0 or next_col >= size) or matrix[next_row][next_col] is not None:
            # Change direction
            direction_index = (direction_index + 1) % 4

        # Move to the next position
        row += directions[direction_index][0]
        col += directions[direction_index][1]

    return matrix
