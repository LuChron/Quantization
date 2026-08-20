import re


def parse(markdown):
    lines = markdown.split('\n')
    result = []
    current_list = None

    for line in lines:
        if line.startswith('###### '):
            result.append(parse_header(line, 6))
        elif line.startswith('##### '):
            result.append(parse_header(line, 5))
        elif line.startswith('#### '):
            result.append(parse_header(line, 4))
        elif line.startswith('### '):
            result.append(parse_header(line, 3))
        elif line.startswith('## '):
            result.append(parse_header(line, 2))
        elif line.startswith('# '):
            result.append(parse_header(line, 1))
        elif line.startswith('* '):
            if current_list is None:
                current_list = ['<ul>']
            current_list.append(parse_list_item(line))
        else:
            if current_list is not None:
                current_list.append('</ul>')
                result.extend(current_list)
                current_list = None
            result.append(parse_paragraph(line))

    if current_list is not None:
        current_list.append('</ul>')
        result.extend(current_list)

    return ''.join(result)


def parse_header(line, level):
    return f'<h{level}>{line[level:].strip()}</h{level}>'


def parse_list_item(line):
    line = line[2:].strip()
    bold_match = re.search(r'__(.*?)__', line)
    italic_match = re.search(r'_(.*?)_', line)
    
    if bold_match:
        line = line.replace(bold_match.group(0), f'<strong>{bold_match.group(1)}</strong>')
    if italic_match:
        line = line.replace(italic_match.group(0), f'<em>{italic_match.group(1)}</em>')
    
    return f'<li>{line}</li>'


def parse_paragraph(line):
    line = line.strip()
    bold_match = re.search(r'__(.*?)__', line)
    italic_match = re.search(r'_(.*?)_', line)
    
    if bold_match:
        line = line.replace(bold_match.group(0), f'<strong>{bold_match.group(1)}</strong>')
    if italic_match:
        line = line.replace(italic_match.group(0), f'<em>{italic_match.group(1)}</em>')
    
    return f'<p>{line}</p>'
