class ConnectGame:
    DIRECTIONS = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),         (0, 1),
        (1, -1), (1, 0), (1, 1)
    ]

    def __init__(self, board):
        self.board = board.split('\n')
        self.size = len(self.board)
        self.rows = len(self.board)
        self.cols = len(self.board[0].split())
        self.player_to_side = {'O': 'top', 'X': 'left'}

    def get_winner(self):
        if self._has_won('O'):
            return 'O'
        elif self._has_won('X'):
            return 'X'
        else:
            return ""

    def _has_won(self, player):
        side = self.player_to_side[player]
        visited = set()
        start_positions = []

        if side == 'top':
            for col in range(self.cols):
                if self.board[0][col * 2] == player:
                    start_positions.append((0, col))
        elif side == 'bottom':
            for col in range(self.cols):
                if self.board[-1][col * 2] == player:
                    start_positions.append((self.rows - 1, col))
        elif side == 'left':
            for row in range(self.rows):
                if self.board[row][0] == player:
                    start_positions.append((row, 0))
        elif side == 'right':
            for row in range(self.rows):
                if self.board[row][-1] == player:
                    start_positions.append((row, self.cols - 1))

        for pos in start_positions:
            if self._dfs(pos, player, visited):
                return True

        return False

    def _dfs(self, pos, player, visited):
        if pos in visited:
            return False
        visited.add(pos)

        x, y = pos
        if self.player_to_side[player] == 'top' and x == self.rows - 1:
            return True
        elif self.player_to_side[player] == 'bottom' and x == 0:
            return True
        elif self.player_to_side[player] == 'left' and y == self.cols - 1:
            return True
        elif self.player_to_side[player] == 'right' and y == 0:
            return True

        for dx, dy in self.DIRECTIONS:
            nx, ny = x + dx, y + dy
            if 0 <= nx < self.rows and 0 <= ny < self.cols and self.board[nx][ny * 2] == player:
                if self._dfs((nx, ny), player, visited):
                    return True

        return False
