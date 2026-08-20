class ConnectGame:
    def __init__(self, board):
        self.board = [list(row) for row in board.split('\n') if row]
        self.size = len(self.board)
        self.directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]

    def get_winner(self):
        if self._has_won('O'):
            return 'O'
        elif self._has_won('X'):
            return 'X'
        else:
            return ''

    def _has_won(self, player):
        if player == 'O':
            start_row = 0
            end_col = self.size - 1
        else:
            start_row = self.size - 1
            end_col = 0
            end_row = 0 if player == 'O' else self.size - 1

        visited = set()
        queue = [(start_row, col) for col in range(self.size) if self.board[start_row][col] == player]

        while queue:
            row, col = queue.pop(0)
            if (row, col) in visited:
                continue
            visited.add((row, col))

            if player == 'O' and col == end_col:
                return player
            elif player == 'X' and row == end_row:
                return player

            for dr, dc in self.directions:
                new_row, new_col = row + dr, col + dc
                if 0 <= new_row < self.size and 0 <= new_col < self.size and self.board[new_row][new_col] == player and (new_row, new_col) not in visited:
                    queue.append((new_row, new_col))

        return ''
