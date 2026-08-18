class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y


class WordSearch:
    DIRECTIONS = [
        (0, 1),  # Left to Right
        (0, -1), # Right to Left
        (1, 0),  # Top to Bottom
        (-1, 0), # Bottom to Top
        (1, 1),  # Diagonal Up Right
        (-1, -1),# Diagonal Down Left
        (1, -1), # Diagonal Down Right
        (-1, 1)  # Diagonal Up Left
    ]

    def __init__(self, puzzle):
        if isinstance(puzzle, str):
            self.puzzle = [list(row) for row in puzzle.split('\n')]
        elif isinstance(puzzle, list):
            self.puzzle = [list(row) for row in puzzle]
        else:
            raise ValueError("Puzzle must be a string or a list of strings")

    def search(self, word):
        rows = len(self.puzzle)
        cols = len(self.puzzle[0])

        for direction in self.DIRECTIONS:
            dx, dy = direction
            for i in range(rows):
                for j in range(cols):
                    if self.puzzle[i][j] == word[0]:
                        found = True
                        for k in range(1, len(word)):
                            ni, nj = i + k * dx, j + k * dy
                            if not (0 <= ni < rows and 0 <= nj < cols) or self.puzzle[ni][nj] != word[k]:
                                found = False
                                break
                        if found:
                            return Point(j, i), Point(j + (len(word) - 1) * dx, i + (len(word) - 1) * dy)

        return None
