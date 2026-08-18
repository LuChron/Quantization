def saddle_points(matrix):
    if not matrix:
        return []

    # Check if the matrix is irregular
    row_length = len(matrix[0])
    for row in matrix:
        if len(row) != row_length:
            raise ValueError("irregular matrix")

    saddle_points = []
    for i, row in enumerate(matrix):
        max_in_row = max(row)
        for j, value in enumerate(row):
            if value == max_in_row:
                min_in_column = min(matrix[k][j] for k in range(len(matrix)))
                if value == min_in_column:
                    saddle_points.append({"row": i + 1, "column": j + 1})

    return saddle_points
