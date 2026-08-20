def spiral_matrix(size):
    if size <= 0:
        return []

    # Initialize the matrix with zeros
    matrix = [[0] * size for _ in range(size)]

    # Define the boundaries
    top, bottom = 0, size - 1
    left, right = 0, size - 1

    # Start filling the matrix with natural numbers
    num = 1

    while top <= bottom and left <= right:
        # Fill the top row
        for i in range(left, right + 1):
            matrix[top][i] = num
            num += 1
        top += 1

        # Fill the right column
        for i in range(top, bottom + 1):
            matrix[i][right] = num
            num += 1
        right -= 1

        # Fill the bottom row
        for i in range(right, left - 1, -1):
            matrix[bottom][i] = num
            num += 1
        bottom -= 1

        # Fill the left column
        for i in range(bottom, top - 1, -1):
            matrix[i][left] = num
            num += 1
        left += 1

    return matrix
