def convert(input_grid):
    if isinstance(input_grid, list):
        input_grid = '\n'.join(input_grid)

    digits = {
        (' _ ', '| |', '|_|'): '0',
        ('   ', '  |', '  |'): '1',
        (' _ ', ' _|', '|_ '): '2',
        (' _ ', ' _|', ' _|'): '3',
        ('   ', '|_ |', '  |'): '4',
        (' _ ', '|_ ', ' _|'): '5',
        (' _ ', '|_ ', '|_|'): '6',
        (' _ ', '  |', '  |'): '7',
        (' _ ', '| |', '|_|'): '8',
        (' _ ', '| |', ' _|'): '9'
    }

    lines = input_grid.strip().split('\n')
    num_rows = len(lines)
    num_cols = len(lines[0]) if num_rows > 0 else 0

    if num_rows % 4 != 0:
        raise ValueError("Number of input lines is not a multiple of four")
    if num_cols % 3 != 0:
        raise ValueError("Number of input columns is not a multiple of three")

    result = []
    for i in range(0, num_rows, 4):
        segments = []
        for k in range(0, num_cols, 3):
            segment = ''.join([lines[i + j][k:k+3] for j in range(4)])
            segments.append(segment)
        segment_str = ''.join(segments)
        if segment_str in digits:
            result.append(digits[segment_str])
        else:
            result.append('?')

    return ','.join(result)
