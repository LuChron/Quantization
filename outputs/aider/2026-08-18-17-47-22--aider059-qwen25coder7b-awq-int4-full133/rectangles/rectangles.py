def rectangles(strings):
    def find_horizontal_lines(strings):
        return [i for i, line in enumerate(strings) if '+' in line]

    def find_vertical_lines(strings):
        width = len(strings[0]) if strings else 0
        return [i for i in range(width) if all(line[i] == '|' for line in strings) if strings]

    def count_rectangles(horizontal_lines, vertical_lines):
        count = 0
        for i in range(len(horizontal_lines)):
            for j in range(i + 1, len(horizontal_lines)):
                h1, h2 = horizontal_lines[i], horizontal_lines[j]
                for k in range(len(vertical_lines)):
                    for l in range(k + 1, len(vertical_lines)):
                        v1, v2 = vertical_lines[k], vertical_lines[l]
                        if (strings[h1][v1:v2] == '+' + '-' * (v2 - v1 - 1) + '+'
                                and strings[h2][v1:v2] == '+' + '-' * (v2 - v1 - 1) + '+'):
                            count += 1
        return count

    if not strings:
        return 0

    horizontal_lines = find_horizontal_lines(strings)
    vertical_lines = find_vertical_lines(strings)
    return count_rectangles(horizontal_lines, vertical_lines)
