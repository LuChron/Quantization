def rectangles(strings):
    def find_lines(lines, direction):
        result = []
        current_line = None
        start_index = -1
        
        for i, line in enumerate(lines):
            if direction == 'horizontal':
                if '+' in line and '-' in line:
                    if current_line is not None:
                        result.append((current_line, i))
                    current_line = i
            elif direction == 'vertical':
                if '|' in line:
                    if current_line is not None:
                        result.append((current_line, i))
                    current_line = i
        
        if current_line is not None:
            result.append((current_line, len(lines)))
        
        return result
    
    horizontal_lines = find_lines(strings, 'horizontal')
    vertical_lines = find_lines(strings, 'vertical')
    
    count = 0
    
    for h1, h2 in horizontal_lines:
        for v1, v2 in vertical_lines:
            if v1 < h1 < v2 < h2:
                count += 1
    
    return count
