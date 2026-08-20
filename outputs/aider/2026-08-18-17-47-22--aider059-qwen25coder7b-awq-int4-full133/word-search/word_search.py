class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y


class WordSearch:
    def __init__(self, puzzle):
        self.puzzle = puzzle
        self.size = len(puzzle)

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

        for i in range(self.size):
            for j in range(self.size):
                for dx, dy in directions:
                    if self._find_word(word, i, j, dx, dy):
                        return (Point(i, j), Point(i + (len(word) - 1) * dx, j + (len(word) - 1) * dy))
        
        return None

    def _find_word(self, word, start_x, start_y, dx, dy):
        for k in range(len(word)):
            nx, ny = start_x + k * dx, start_y + k * dy
            if not (0 <= nx < self.size and 0 <= ny < self.size) or self.puzzle[nx][ny] != word[k]:
                break
        else:
            return True
        return False
