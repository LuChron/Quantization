def convert(input_grid):
    # Define the mapping of OCR patterns to digits
    OCR_DIGITS = {
        ' _ | ||_|': '0',
        '     |  ': '1',
        ' _  _||_': '2',
        ' _  _| _|': '3',
        '   |_|  ': '4',
        ' _ |_  _|': '5',
        ' _ |_ |_|': '6',
        ' _   |  ': '7',
        ' _ |_||_|': '8',
        ' _ |_| _|': '9'
    }

    # Convert list to string if necessary
    if isinstance(input_grid, list):
        input_grid = '\n'.join(input_grid)

    # Split the input grid into individual digits
    lines = input_grid.split('\n')
    num_digits = len(lines[0]) // 3

    # Check if the number of lines is a multiple of 4
    if len(lines) % 4 != 0:
        raise ValueError("Number of input lines is not a multiple of four")

    # Check if the number of columns is a multiple of 3
    if len(lines[0]) % 3 != 0:
        raise ValueError("Number of input columns is not a multiple of three")

    result = []
    for i in range(0, len(lines), 4):
        digit = ''
        for j in range(num_digits):
            pattern = ''.join(lines[i+k][j*3:(j+1)*3] for k in range(4))
            digit += OCR_DIGITS.get(pattern, '?')
        result.append(digit)

    return ','.join(result)
