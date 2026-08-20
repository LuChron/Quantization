def annotate(minefield):
    if not minefield:
        return []

    rows = len(minefield)
    cols = len(minefield[0])

    def is_valid_board():
        for row in minefield:
            if len(row) != cols:
                return False
            for char in row:
                if char not in ['*', ' ']:
                    return False
        return True

    if not is_valid_board():
        raise ValueError("The board is invalid with current input.")

    result = []
    directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]

    for i in range(rows):
        new_row = []
        for j in range(cols):
            if minefield[i][j] == '*':
                new_row.append('*')
            else:
                mine_count = sum(
                    1 for di, dj in directions
                    if 0 <= i + di < rows and 0 <= j + dj < cols and minefield[i + di][j + dj] == '*'
                )
                new_row.append(str(mine_count) if mine_count > 0 else ' ')
        result.append(''.join(new_row))

    return result
