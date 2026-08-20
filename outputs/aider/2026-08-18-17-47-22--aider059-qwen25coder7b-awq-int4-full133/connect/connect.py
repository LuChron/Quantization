class ConnectGame:
    def __init__(self, board):
        self.board = [list(row) for row in board.split('\n') if row]
        self.size = len(self.board)
        self.directions = [
            (-1, -1), (-1, 0), (0, -1), (0, 1), (1, 0), (1, 1)
        ]

    def get_winner(self):
        if self._has_connected('O'):
            return 'O'
        elif self._has_connected('X'):
            return 'X'
        else:
            return ''

    def _has_connected(self, player):
        visited = [[False] * self.size for _ in range(self.size)]
        
        # Check connections for player 'O' from top to bottom
        if player == 'O':
            for col in range(self.size):
                if self._dfs(player, 0, col, visited):
                    return True
        
        # Check connections for player 'X' from left to right
        elif player == 'X':
            for row in range(self.size):
                if self._dfs(player, row, 0, visited):
                    return True
        
        return False

    def _dfs(self, player, row, col, visited):
        if row < 0 or row >= self.size or col < 0 or col >= self.size or visited[row][col]:
            return False
        if self.board[row][col] != player:
            return False
        
        visited[row][col] = True
        
        if player == 'O' and row == self.size - 1:
            return True
        elif player == 'X' and col == self.size - 1:
            return True
        
        for dr, dc in self.directions:
            if self._dfs(player, row + dr, col + dc, visited):
                return True
        
        return False
