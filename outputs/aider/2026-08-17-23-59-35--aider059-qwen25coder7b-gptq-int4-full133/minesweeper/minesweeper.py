def annotate(minefield):
    if not minefield or not all(len(row) == len(minefield[0]) for row in minefield):
        raise ValueError("The board is invalid with current input.")

    def count_adjacent_mines(x, y):
        count = 0
        for i in range(max(0, x-1), min(len(minefield), x+2)):
            for j in range(max(0, y-1), min(len(minefield[0]), y+2)):
                if minefield[i][j] == '*':
                    count += 1
        return count

    result = []
    for i in range(len(minefield)):
        new_row = ''
        for j in range(len(minefield[0])):
            if minefield[i][j] != '.' and minefield[i][j] != '*':
                raise ValueError("Invalid character found on the board.")
            if minefield[i][j] == '*':
                new_row += '*'
            else:
                adjacent_mines = count_adjacent_mines(i, j)
                new_row += str(adjacent_mines) if adjacent_mines > 0 else ' '
        result.append(new_row)

    return result
