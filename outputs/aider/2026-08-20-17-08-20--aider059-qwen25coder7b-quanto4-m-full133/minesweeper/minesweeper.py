def annotate(minefield):
    if not all(len(row) == len(minefield[0]) for row in minefield):
        raise ValueError("The board is invalid with current input.")
    
    for row in minefield:
        for cell in row:
            if cell != '*' and cell != ' ':
                raise ValueError("Invalid character in the minefield.")

    def count_mines(x, y):
        count = 0
        for i in range(max(0, x-1), min(x+2, len(minefield))):
            for j in range(max(0, y-1), min(y+2, len(minefield[0]))):
                if minefield[i][j] == '*':
                    count += 1
        return count

    result = []
    for i, row in enumerate(minefield):
        new_row = []
        for j, cell in enumerate(row):
            if cell == '*':
                new_row.append('*')
            else:
                mine_count = count_mines(i, j)
                new_row.append(str(mine_count) if mine_count > 0 else ' ')
        result.append(''.join(new_row))
    
    return result
