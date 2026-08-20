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
        if not (0 <= x < self.cols and 0 <= y < self.rows):
            raise ValueError('Invalid coordinate')

        visited = set()
        territory = set()
        stack = [(x, y)]

        while stack:
            cx, cy = stack.pop()
            if (cx, cy) in visited:
                continue
            visited.add((cx, cy))
            territory.add((cx, cy))

            color = self.board[cy][cx]
            if color != ' ':
                continue

            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nx, ny = cx + dx, cy + dy
                if 0 <= nx < self.cols and 0 <= ny < self.rows and (nx, ny) not in visited:
                    stack.append((nx, ny))

        owner = ''
        for cx, cy in territory:
            if self.board[cy][cx] != ' ':
                owner = self.board[cy][cx]
                break

        return owner, territory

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
                if (x, y) in visited:
                    continue
                visited.add((x, y))
                color = self.board[y][x]
                if color == ' ':
                    owner, territory = self.territory(x, y)
                    for coord in territory:
                        result[owner].add(coord)
                elif color in [self.WHITE, self.BLACK]:
                    result[color].add((x, y))

        return result
