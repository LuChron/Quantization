class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y


class WordSearch:
    def __init__(self, puzzle):
        if isinstance(puzzle, list):
            puzzle = '\n'.join(puzzle)
        self.puzzle = [list(row) for row in puzzle.split('\n')]

    def search(self, word):
        rows = self.puzzle
        cols = [''.join(row[i] for row in rows) for i in range(len(rows))]
        diags = []
        anti_diags = []

        # Diagonals
        for i in range(len(rows)):
            diag = ''.join(rows[i][j] for j in range(len(rows)) if i + j < len(rows))
            anti_diag = ''.join(rows[i][j] for j in range(len(rows)) if i - j >= 0)
            diags.append(diag)
            anti_diags.append(anti_diag)

        # Reverse diagonals
        for i in range(len(rows)):
            rev_diag = ''.join(rows[i][j] for j in range(len(rows)) if i + j < len(rows))
            rev_anti_diag = ''.join(rows[i][j] for j in range(len(rows)) if i - j >= 0)
            diags.append(rev_diag[::-1])
            anti_diags.append(rev_anti_diag[::-1])

        def find_word(word, lines):
            for i, line in enumerate(lines):
                start_index = line.find(word)
                if start_index != -1:
                    return Point(start_index, i)
                reverse_line = line[::-1]
                start_index = reverse_line.find(word)
                if start_index != -1:
                    return Point(len(line) - start_index - 1, i)
            return None

        result = {}
        for direction, lines in [('rows', rows), ('cols', cols), ('diags', diags), ('anti-diags', anti_diags)]:
            start = find_word(word, lines)
            end = find_word(word[::-1], lines)
            if start and end:
                result[word] = (start, end)

        return result
