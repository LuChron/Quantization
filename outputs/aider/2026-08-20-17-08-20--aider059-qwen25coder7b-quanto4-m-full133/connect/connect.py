class ConnectGame:
    def __init__(self, board):
        self.board = [list(row) for row in board.split('\n') if row]
        self.size = len(self.board)
        self.player_o_wins = False
        self.player_x_wins = False

    def get_winner(self):
        if self.check_winner('O'):
            self.player_o_wins = True
        if self.check_winner('X'):
            self.player_x_wins = True

        if self.player_o_wins and self.player_x_wins:
            return ""
        elif self.player_o_wins:
            return 'O'
        elif self.player_x_wins:
            return 'X'
        else:
            return ""

    def check_winner(self, player):
        if player == 'O':
            # Check vertical connections for player 'O'
            for col in range(self.size):
                if self.board[0][col] == player and self._is_connected((0, col), player, set()):
                    return True
        elif player == 'X':
            # Check horizontal connections for player 'X'
            for row in range(self.size):
                if self.board[row][0] == player and self._is_connected((row, 0), player, set()):
                    return True
        return False

    def _is_connected(self, start, player, visited):
        x, y = start
        if x < 0 or x >= self.size or y < 0 or y >= self.size or self.board[x][y] != player or (x, y) in visited:
            return False

        visited.add((x, y))

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, 1), (1, -1)]
        for dx, dy in directions:
            if self._is_connected((x + dx, y + dy), player, visited):
                return True

        return False
