def rectangles(strings):
    def find_lines(lines, direction):
        lines = [line.strip() for line in lines]
        indices = []
        for i, line in enumerate(lines):
            if direction == 'horizontal':
                if '+' in line and '-' in line:
                    indices.append(i)
            else:
                if '|' in line and ' ' in line:
                    indices.append(i)
        return indices

    def count_rectangles(horizontals, verticals):
        count = 0
        for i in range(len(horizontals) - 1):
            for j in range(i + 1, len(horizontals)):
                top = horizontals[i]
                bottom = horizontals[j]
                height = j - i
                for k in range(len(verticals) - 1):
                    for l in range(k + 1, len(verticals)):
                        left = verticals[k]
                        right = verticals[l]
                        width = l - k
                        if (top[left:right] == '+' + '-' * (width - 2) + '+'
                                and bottom[left:right] == '+' + '-' * (width - 2) + '+'):
                            count += 1
        return count

    horizontals = find_lines(strings, 'horizontal')
    verticals = find_lines(strings, 'vertical')

    return count_rectangles(horizontals, verticals)
