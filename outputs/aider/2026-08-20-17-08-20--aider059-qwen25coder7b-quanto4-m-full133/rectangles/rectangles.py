def rectangles(strings):
    if not strings:
        return 0

    def find_horizontal_lines(strings):
        horizontal_lines = []
        for i, line in enumerate(strings):
            if line.startswith('+') and line.endswith('+'):
                horizontal_lines.append(i)
        return horizontal_lines

    def find_vertical_lines(strings):
        vertical_lines = []
        max_length = len(strings[0])
        for j in range(1, max_length - 1):
            if strings[0][j] == '+' and strings[-1][j] == '+':
                vertical_line = []
                for i in range(1, len(strings) - 1):
                    if strings[i][j] == '|':
                        vertical_line.append(i)
                if vertical_line:
                    vertical_lines.append(vertical_line)
        return vertical_lines

    horizontal_lines = find_horizontal_lines(strings)
    vertical_lines = find_vertical_lines(strings)

    count = 0
    for i in range(len(horizontal_lines)):
        for j in range(i + 1, len(horizontal_lines)):
            h1, h2 = horizontal_lines[i], horizontal_lines[j]
            for k in range(len(vertical_lines)):
                for l in range(k + 1, len(vertical_lines)):
                    v1, v2 = vertical_lines[k], vertical_lines[l]
                    if all(strings[h1][v] in ['+', '-'] and strings[h2][v] in ['+', '-'] for v in v1) and \
                       all(strings[i][v1[0]] in ['+', '|'] and strings[i][v2[0]] in ['+', '|'] for i in v1):
                        count += 1

    return count
