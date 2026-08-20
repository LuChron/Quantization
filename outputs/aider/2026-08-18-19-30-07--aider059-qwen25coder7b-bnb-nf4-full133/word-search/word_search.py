class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y


class WordSearch:
    DIRECTIONS = [
        (0, 1),  # Right
        (0, -1), # Left
        (1, 0),  # Down
        (-1, 0), # Up
        (1, 1),  # Down-Right
        (-1, -1),# Up-Left
        (1, -1), # Down-Left
        (-1, 1)  # Up-Right
    ]

    def __init__(self, puzzle):
        if isinstance(puzzle, list):
            self.puzzle = [list(row) for row in ''.join(puzzle).split('\n')]
        elif isinstance(puzzle, str):
            self.puzzle = [list(row) for row in puzzle.split('\n')]
        else:
            raise ValueError("Invalid puzzle input type")

    def search(self, word):
        for direction in self.DIRECTIONS:
            result = self._search_in_direction(word, direction)
            if result:
                return result
        return None

    def _search_in_direction(self, word, direction):
        rows, cols = len(self.puzzle), len(self.puzzle[0])
        word_len = len(word)

        for i in range(rows):
            for j in range(cols):
                if self.puzzle[i][j] == word[0]:
                    start = Point(j, i)
                    end = Point(j + direction[0] * (word_len - 1), i + direction[1] * (word_len - 1))
                    if self._is_valid_position(end) and self._check_word(start, end, word):
                        return {'start': start.__dict__, 'end': end.__dict__}
        return None

    def _is_valid_position(self, point):
        rows, cols = len(self.puzzle), len(self.puzzle[0])
        return 0 <= point.x < cols and 0 <= point.y < rows

    def _check_word(self, start, end, word):
        dx, dy = end.x - start.x, end.y - start.y
        step = 1 if dx >= 0 else -1
        for i in range(len(word)):
            x, y = start.x + dx * i // abs(dx), start.y + dy * i // abs(dy)
            if self.puzzle[y][x] != word[i]:
                return False
        return True
