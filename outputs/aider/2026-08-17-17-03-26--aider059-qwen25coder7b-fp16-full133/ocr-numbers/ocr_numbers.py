def convert(input_grid):
    # Check if input_grid is a list and join it into a single string
    if isinstance(input_grid, list):
        input_grid = '\n'.join(input_grid)

    # Define the digit patterns
    digit_patterns = {
        ' _ | ||_|': '0',
        '     |  ': '1',
        ' _  _||_ ': '2',
        ' _  _| _|': '3',
        '   |_|  ': '4',
        ' _ |_  _|': '5',
        ' _ |_ |_|': '6',
        ' _   |  ': '7',
        ' _ |_||_|': '8',
        ' _ |_| _|': '9'
    }

    # Split the input grid into lines
    lines = input_grid.strip().split('\n')

    # Validate the number of lines
    if len(lines) % 4 != 0:
        raise ValueError("Number of input lines is not a multiple of four")

    # Validate the number of columns
    num_columns = len(lines[0])
    if num_columns % 3 != 0:
        raise ValueError("Number of input columns is not a multiple of three")

    # Process each digit
    result = []
    for i in range(0, len(lines), 4):
        digit_line = ''.join(lines[i:i+4])
        digit_str = ''
        for j in range(0, num_columns, 3):
            segment = digit_line[j:j+3]
            digit_str += digit_patterns.get(segment, '?')
        result.append(digit_str)

    return ','.join(result)
