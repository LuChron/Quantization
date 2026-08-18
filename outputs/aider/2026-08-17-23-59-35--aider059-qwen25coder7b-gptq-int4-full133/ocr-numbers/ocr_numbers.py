def convert(input_grid):
    # Define the digit patterns
    digit_patterns = {
        ' _ | ||_|   ': '0',
        '     |  |   ': '1',
        ' _  _||_    ': '2',
        ' _  _| _|   ': '3',
        '   |_|  |   ': '4',
        ' _ |_  _|   ': '5',
        ' _ |_ |_|   ': '6',
        ' _   |  |   ': '7',
        ' _ |_||_|   ': '8',
        ' _ |_  _|   ': '9'
    }

    # Split the input grid into individual digits
    digits = []
    row_index = 0
    while row_index < len(input_grid):
        if all(cell == ' ' for cell in input_grid[row_index]):
            # Empty line, treat as a separator
            digits.append('?')
            row_index += 1
            continue
        
        digit = ''
        for col_index in range(0, len(input_grid[row_index]), 3):
            segment = ''.join(input_grid[row_index + i][col_index:col_index + 3] for i in range(3))
            digit += digit_patterns.get(segment, '?')
        
        digits.append(digit)
        row_index += 3

    # Join the digits with commas
    result = ','.join(digits)

    # Check if the input grid has the correct dimensions
    expected_rows = len(input_grid) // 3
    actual_rows = len(input_grid) // 3
    expected_columns = len(input_grid[0]) // 3
    actual_columns = len(input_grid[0]) // 3

    if actual_rows != expected_rows:
        raise ValueError("Number of input lines is not a multiple of three")
    if actual_columns != expected_columns:
        raise ValueError("Number of input columns is not a multiple of three")

    return result
