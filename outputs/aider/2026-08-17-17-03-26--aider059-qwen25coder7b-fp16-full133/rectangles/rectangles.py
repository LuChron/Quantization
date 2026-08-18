def rectangles(strings):
    if not strings:
        return 0

    def find_horizontal_lines(strings):
        return [y for y, row in enumerate(strings) if '+' in row]

    def find_vertical_lines(strings):
        width = len(strings[0])
        return [x for x in range(width) if all(row[x] == '|' for row in strings)]

    def count_rectangles(horizontal_lines, vertical_lines):
        count = 0
        for i in range(len(horizontal_lines)):
            for j in range(i + 1, len(horizontal_lines)):
                top_line = horizontal_lines[i]
                bottom_line = horizontal_lines[j]
                height = bottom_line - top_line - 1
                if height <= 0:
                    continue
                for k in range(len(vertical_lines)):
                    for l in range(k + 1, len(vertical_lines)):
                        left_line = vertical_lines[k]
                        right_line = vertical_lines[l]
                        width = right_line - left_line - 1
                        if width > 0:
                            # Check if the corners are present
                            if ('+' in strings[top_line][left_line] and
                                '+' in strings[top_line][right_line] and
                                '+' in strings[bottom_line][left_line] and
                                '+' in strings[bottom_line][right_line]):
                                count += 1
        return count

    horizontal_lines = find_horizontal_lines(strings)
    vertical_lines = find_vertical_lines(strings)
    return count_rectangles(horizontal_lines, vertical_lines)
