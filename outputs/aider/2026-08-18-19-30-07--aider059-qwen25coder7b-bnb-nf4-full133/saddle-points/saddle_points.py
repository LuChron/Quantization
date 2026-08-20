def saddle_points(matrix):
    if not matrix:
        return []

    # Check if the matrix is irregular
    row_length = len(matrix[0])
    if not all(len(row) == row_length for row in matrix):
        raise ValueError("irregular matrix")

    saddle_points = []
    for i, row in enumerate(matrix):
        max_in_row = max(row)
        for j, value in enumerate(row):
            if value == max_in_row and all(value <= matrix[x][j] for x in range(len(matrix))):
                saddle_points.append({"row": i, "column": j})

    return saddle_points
