def convert(input_grid):
    # Define the mapping of OCR patterns to digits
    OCR_DIGITS = {
        (' _ ', '| |', '|_|'): '0',
        ('   ', '  |', '  |'): '1',
        (' _ ', ' _|', '|_ '): '2',
        (' _ ', ' _|', ' _|'): '3',
        ('   ', '|_| ', '  |'): '4',
        (' _ ', '|_  ', ' _|'): '5',
        (' _ ', '|_  ', '|_|'): '6',
        (' _ ', '  |', '  |'): '7',
        (' _ ', '|_| ', '|_|'): '8',
        (' _ ', '|_| ', ' _|'): '9'
    }

    # Split the input grid into individual digits
    digits = []
    lines = input_grid.split('\n')
    for i in range(0, len(lines), 4):
        digit = tuple(lines[i:i+4])
        digits.append(digit)

    # Check if the input grid has the correct dimensions
    if len(lines) % 4 != 0:
        raise ValueError("Number of input lines is not a multiple of four")
    if len(lines[0]) % 3 != 0:
        raise ValueError("Number of input columns is not a multiple of three")

    # Convert each digit to its corresponding number
    result = []
    for digit in digits:
        if digit in OCR_DIGITS:
            result.append(OCR_DIGITS[digit])
        else:
            result.append('?')

    # Join the results with commas
    return ','.join(result)
