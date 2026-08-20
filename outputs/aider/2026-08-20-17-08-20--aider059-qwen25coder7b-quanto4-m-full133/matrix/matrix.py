class Matrix:
    def __init__(self, matrix_string):
        # Split the input string into rows based on newline characters
        rows = matrix_string.strip().split('\n')
        # Convert each row into a list of integers and store them in a 2D list
        self.matrix = [list(map(int, row.split())) for row in rows]

    def row(self, index):
        # Return the specified row (index is 0-based)
        return self.matrix[index - 1]

    def column(self, index):
        # Return the specified column (index is 0-based)
        return [row[index - 1] for row in self.matrix]
