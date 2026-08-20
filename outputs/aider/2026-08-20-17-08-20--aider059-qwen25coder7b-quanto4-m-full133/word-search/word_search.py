class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y


class WordSearch:
    def __init__(self, puzzle):
        if isinstance(puzzle, str):
            self.puzzle = [list(row) for row in puzzle.split('\n')]
        elif isinstance(puzzle, list):
            self.puzzle = [list(row) for row in puzzle]
        else:
            raise ValueError("Puzzle must be a string or a list of strings")

    def search(self, word):
        directions = [
            (0, 1),  # Right
            (0, -1), # Left
            (1, 0),  # Down
            (-1, 0), # Up
            (1, 1),  # Down-Right
            (1, -1), # Down-Left
            (-1, 1), # Up-Right
            (-1, -1) # Up-Left
        ]

        for direction in directions:
            for i in range(len(self.puzzle)):
                for j in range(len(self.puzzle[i])):
                    if self._match(word, i, j, direction):
                        return {
                            'start': Point(j, i),
                            'end': Point(j + len(word) * direction[0] - direction[0], i + len(word) * direction[1] - direction[1])
                        }

        return None

    def _match(self, word, start_x, start_y, direction):
        for i in range(len(word)):
            dx, dy = direction
            nx, ny = start_x + i * dx, start_y + i * dy
            if not (0 <= nx < len(self.puzzle) and 0 <= ny < len(self.puzzle[nx])) or self.puzzle[nx][ny] != word[i]:
                return False
        return True
