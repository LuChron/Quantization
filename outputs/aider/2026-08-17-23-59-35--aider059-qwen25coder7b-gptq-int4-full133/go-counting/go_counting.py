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
        self.cols = len(board[0])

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
        color = self.board[y][x]

        if color != ' ':
            return ('', set())

        def dfs(i, j):
            if (i, j) in visited or i < 0 or i >= self.cols or j < 0 or j >= self.rows:
                return
            visited.add((i, j))
            territory.add((i, j))
            if self.board[j][i] == ' ':
                dfs(i + 1, j)
                dfs(i - 1, j)
                dfs(i, j + 1)
                dfs(i, j - 1)

        dfs(x, y)

        # Check if the territory is surrounded by the same color
        surrounded = True
        for i, j in territory:
            if i > 0 and self.board[j][i - 1] != color:
                surrounded = False
            if i < self.cols - 1 and self.board[j][i + 1] != color:
                surrounded = False
            if j > 0 and self.board[j - 1][i] != color:
                surrounded = False
            if j < self.rows - 1 and self.board[j + 1][i] != color:
                surrounded = False

        if surrounded:
            return (color, territory)
        else:
            return ('', territory)

    def territories(self):
        """Find the owners and the territories of the whole board

        Args:
            none

        Returns:
            dict(str, set): A dictionary whose key being the owner
                        , i.e. "W", "B".  The value being a set
                        of coordinates owned by the owner.
        """
        result = {self.WHITE: set(), self.BLACK: set()}
        visited = set()

        for y in range(self.rows):
            for x in range(self.cols):
                if (x, y) not in visited and self.board[y][x] == ' ':
                    color, territory = self.territory(x, y)
                    if color:
                        result[color].update(territory)
                    visited.update(territory)

        return result
