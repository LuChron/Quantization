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
        col_index = row.index(max_in_row)
        min_in_col = min(matrix[j][col_index] for j in range(len(matrix)))
        if max_in_row == min_in_col:
            saddle_points.append({"row": i + 1, "column": col_index + 1})

    return saddle_points
