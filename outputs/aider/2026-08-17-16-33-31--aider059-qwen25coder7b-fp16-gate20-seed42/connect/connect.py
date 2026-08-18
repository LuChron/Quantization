class ConnectGame:
    DIRECTIONS = [
        (-1, -1), (-1, 0), (-1, 1),
        (1, -1), (1, 0), (1, 1)
    ]

    def __init__(self, board):
        self.board = [list(row) for row in board.split('\n') if row]
        self.size = len(self.board)
        self.player_o_wins = False
        self.player_x_wins = False

    def get_winner(self):
        if self.player_o_wins:
            return 'O'
        elif self.player_x_wins:
            return 'X'
        else:
            return ""

    def _is_valid_move(self, x, y):
        return 0 <= x < self.size and 0 <= y < self.size

    def _dfs(self, x, y, player, visited):
        if (x, y) in visited:
            return
        visited.add((x, y))
        if player == 'O':
            if x == self.size - 1:
                self.player_o_wins = True
                return
        elif player == 'X':
            if y == self.size - 1:
                self.player_x_wins = True
                return

        for dx, dy in self.DIRECTIONS:
            nx, ny = x + dx, y + dy
            if self._is_valid_move(nx, ny) and self.board[nx][ny] == player:
                self._dfs(nx, ny, player, visited)

    def check_winner(self):
        # Check for player 'O' winning from top to bottom
        for y in range(self.size):
            if self.board[0][y] == 'O':
                self._dfs(0, y, 'O', set())

        # Check for player 'X' winning from left to right
        for x in range(self.size):
            if self.board[x][0] == 'X':
                self._dfs(x, 0, 'X', set())
