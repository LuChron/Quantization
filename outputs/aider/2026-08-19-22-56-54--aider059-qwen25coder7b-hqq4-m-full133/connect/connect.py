class ConnectGame:
    DIRECTIONS = [
        (-1, -1), (-1, 0), (-1, 1),
        (1, -1), (1, 0), (1, 1)
    ]

    def __init__(self, board):
        self.board = [list(row) for row in board.split('\n') if row]
        self.size = len(self.board)
        self.player_to_side = {'O': 'top', 'X': 'left'}

    def get_winner(self):
        for player, side in self.player_to_side.items():
            if self._has_connected(player, side):
                return player
        return ""

    def _has_connected(self, player, side):
        visited = set()
        start_positions = []

        if side == 'top':
            for col in range(self.size):
                if self.board[0][col] == player:
                    start_positions.append((0, col))
        elif side == 'bottom':
            for col in range(self.size):
                if self.board[-1][col] == player:
                    start_positions.append((self.size - 1, col))
        elif side == 'left':
            for row in range(self.size):
                if self.board[row][0] == player:
                    start_positions.append((row, 0))
        elif side == 'right':
            for row in range(self.size):
                if self.board[row][-1] == player:
                    start_positions.append((row, self.size - 1))

        for start_pos in start_positions:
            if self._dfs(start_pos, player, visited):
                return True
        return False

    def _dfs(self, pos, player, visited):
        if pos in visited:
            return False
        visited.add(pos)

        x, y = pos
        if (side := self._get_side(x, y)) == player:
            return True

        for dx, dy in self.DIRECTIONS:
            nx, ny = x + dx, y + dy
            if 0 <= nx < self.size and 0 <= ny < self.size and self.board[nx][ny] == player:
                if self._dfs((nx, ny), player, visited):
                    return True

        return False

    def _get_side(self, x, y):
        if x == 0:
            return 'top'
        elif x == self.size - 1:
            return 'bottom'
        elif y == 0:
            return 'left'
        elif y == self.size - 1:
            return 'right'
        else:
            raise ValueError("Position is not on the edge")
