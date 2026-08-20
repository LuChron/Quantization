def convert(input_grid):
    # Define the mapping of OCR patterns to digits
    OCR_MAP = {
        (' _ ', '| |', '|_|'): '0',
        ('   ', '  |', '  |'): '1',
        (' _ ', ' _|', '|_ '): '2',
        (' _ ', ' _|', ' _|'): '3',
        ('   ', '|| ', '  |'): '4',
        (' _ ', '|_ ', ' _|'): '5',
        (' _ ', '|_ ', '|_|'): '6',
        (' _ ', '  |', '  |'): '7',
        (' _ ', '| |', '|_|'): '8',
        (' _ ', '| |', ' _|'): '9'
    }

    # Convert list to string if necessary
    if isinstance(input_grid, list):
        input_grid = '\n'.join(input_grid)

    # Split the input grid into individual digits
    lines = input_grid.strip().split('\n')
    num_digits = len(lines) // 4
    num_columns = len(lines[0]) // 3

    if num_digits % 4 != 0:
        raise ValueError("Number of input lines is not a multiple of four")
    if num_columns % 3 != 0:
        raise ValueError("Number of input columns is not a multiple of three")

    result = []
    for i in range(num_digits):
        digit_pattern = tuple(''.join(lines[j][i*3:(i+1)*3] for j in range(4))
                             for i in range(3))
        if digit_pattern in OCR_MAP:
            result.append(OCR_MAP[digit_pattern])
        else:
            result.append('?')

    return ','.join(result)
