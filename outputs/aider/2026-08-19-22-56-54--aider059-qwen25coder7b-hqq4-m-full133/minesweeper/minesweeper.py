def annotate(minefield):
    def is_valid_board(board):
        if not board:
            return True  # Allow empty board
        row_length = len(board[0])
        for row in board:
            if len(row) != row_length:
                return False
            if not all(char in [' ', '*'] for char in row):
                return False
        return True

    def count_adjacent_mines(x, y):
        count = 0
        for i in range(max(0, x-1), min(len(minefield), x+2)):
            for j in range(max(0, y-1), min(len(minefield[0]), y+2)):
                if minefield[i][j] == '*':
                    count += 1
        return count

    if not is_valid_board(minefield):
        raise ValueError("The board is invalid with current input.")

    result = []
    for i, row in enumerate(minefield):
        new_row = ''
        for j, cell in enumerate(row):
            if cell == '*':
                new_row += '*'
            else:
                adjacent_mines = count_adjacent_mines(i, j)
                new_row += str(adjacent_mines) if adjacent_mines > 0 else ' '
        result.append(new_row)

    return result
