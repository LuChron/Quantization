def rectangles(strings):
    def find_lines(lines):
        result = []
        start = None
        for i, char in enumerate(lines):
            if char == '+':
                if start is not None:
                    result.append((start, i))
                start = i
        if start is not None:
            result.append((start, len(lines)))
        return result

    def count_rectangles(horizontal_lines, vertical_lines):
        count = 0
        for i in range(len(horizontal_lines) - 1):
            for j in range(i + 1, len(horizontal_lines)):
                h1, h2 = horizontal_lines[i], horizontal_lines[j]
                for k in range(len(vertical_lines) - 1):
                    for l in range(k + 1, len(vertical_lines)):
                        v1, v2 = vertical_lines[k], vertical_lines[l]
                        if h1 <= v1 < v2 <= h2:
                            # Ensure the sides are properly aligned
                            if (v1[1] >= h1[0] and v1[1] <= h2[0]) and (v2[1] >= h1[0] and v2[1] <= h2[0]):
                                count += 1
        return count

    horizontal_lines = [find_lines(line) for line in strings]
    vertical_lines = [find_lines(''.join(row)) for row in zip(*strings)]

    total_count = 0
    for h_lines, v_lines in zip(horizontal_lines, vertical_lines):
        total_count += count_rectangles(h_lines, v_lines)

    return total_count
