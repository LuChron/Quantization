class Board:
    """Count territories of each player in a Go game

    Args:
        board (list[str]): A two-dimensional Go board
    """

    WHITE = 'W'
    BLACK = 'B'

    def __init__(self, board):
        self.board = board
        self.rows = len(board)
        self.cols = len(board[0]) if self.rows > 0 else 0

    def _is_valid_coordinate(self, x, y):
        return 0 <= x < self.cols and 0 <= y < self.rows

    def _get_neighbors(self, x, y):
        neighbors = []
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if self._is_valid_coordinate(nx, ny):
                neighbors.append((nx, ny))
        return neighbors

    def _dfs(self, x, y, color, visited):
        stack = [(x, y)]
        while stack:
            cx, cy = stack.pop()
            if (cx, cy) not in visited:
                visited.add((cx, cy))
                for nx, ny in self._get_neighbors(cx, cy):
                    if self.board[nx][ny] == color:
                        stack.append((nx, ny))

    def territory(self, x, y):
        """Find the owner and the territories given a coordinate on
           the board

        Args:
            x (int): Column on the board
            y (int): Row on the board

        Returns:
            (str, set): A tuple, the first element being the owner
                        of that area.  One of "W", "B", "".  The
                        second being a set of coordinates, representing
                        the owner's territories.
        """
        if not self._is_valid_coordinate(x, y):
            raise ValueError('Invalid coordinate')

        color = self.board[y][x]
        if color != ' ':
            return ('', set())

        visited = set()
        territory = set()
        self._dfs(x, y, ' ', visited)

        for cell in visited:
            territory.add(cell)

        return ('W' if territory & set(filter(lambda p: self.board[p[1]][p[0]] == self.WHITE, territory)) else 
                'B' if territory & set(filter(lambda p: self.board[p[1]][p[0]] == self.BLACK, territory)) else 
                '', territory)

    def territories(self):
        """Find the owners and the territories of the whole board

        Args:
            none

        Returns:
            dict(str, set): A dictionary whose key being the owner
                        , i.e. "W", "B", "".  The value being a set
                        of coordinates owned by the owner.
        """
        result = {self.WHITE: set(), self.BLACK: set(), '': set()}
        visited = set()

        for y in range(self.rows):
            for x in range(self.cols):
                if (x, y) not in visited and self.board[y][x] == ' ':
                    territory = set()
                    self._dfs(x, y, ' ', visited)
                    for cell in visited:
                        territory.add(cell)
                    result[self.WHITE] |= territory if territory & set(filter(lambda p: self.board[p[1]][p[0]] == self.WHITE, territory)) else set()
                    result[self.BLACK] |= territory if territory & set(filter(lambda p: self.board[p[1]][p[0]] == self.BLACK, territory)) else set()
                    result[''] |= territory if territory & set(filter(lambda p: self.board[p[1]][p[0]] == ' ', territory)) else set()

        return result
