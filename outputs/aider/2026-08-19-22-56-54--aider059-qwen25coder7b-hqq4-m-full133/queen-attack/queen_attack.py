class Queen:
    def __init__(self, row, column):
        self.row = row
        self.column = column
        self.validate_position()

    def validate_position(self):
        if self.row < 0:
            raise ValueError("row not positive")
        if self.row >= 8:
            raise ValueError("row not on board")
        if self.column < 0:
            raise ValueError("column not positive")
        if self.column >= 8:
            raise ValueError("column not on board")

    def can_attack(self, another_queen):
        if self.row == another_queen.row and self.column == another_queen.column:
            raise ValueError("Invalid queen position: both queens in the same square")

        # Check if they are on the same row or column
        if self.row == another_queen.row or self.column == another_queen.column:
            return True

        # Check if they are on the same diagonal
        if abs(self.row - another_queen.row) == abs(self.column - another_queen.column):
            return True

        return False
