import re

def parse(markdown):
    lines = markdown.split('\n')
    result = []
    current_list = None

    for line in lines:
        if line.startswith('###### '):
            if current_list:
                result.extend(current_list)
                current_list = None
            result.append(parse_header(line, 6))
        elif line.startswith('##### '):
            if current_list:
                result.extend(current_list)
                current_list = None
            result.append(parse_header(line, 5))
        elif line.startswith('#### '):
            if current_list:
                result.extend(current_list)
                current_list = None
            result.append(parse_header(line, 4))
        elif line.startswith('### '):
            if current_list:
                result.extend(current_list)
                current_list = None
            result.append(parse_header(line, 3))
        elif line.startswith('## '):
            if current_list:
                result.extend(current_list)
                current_list = None
            result.append(parse_header(line, 2))
        elif line.startswith('# '):
            if current_list:
                result.extend(current_list)
                current_list = None
            result.append(parse_header(line, 1))
        elif line.startswith('*'):
            if not current_list:
                current_list = []
            current_list.append(parse_list_item(line))
        else:
            if current_list:
                result.append(f'<ul>{"".join(current_list)}</ul>')
                current_list = None
            result.append(parse_paragraph(line))

    if current_list:
        result.append(f'<ul>{"".join(current_list)}</ul>')

    return ''.join(result)


def parse_header(line, level):
    return f'<h{level}>{line[level:].strip()}</h{level}>'


def parse_list_item(line):
    line = line.strip('*').strip()
    return f'<li>{parse_inline(line)}</li>'


def parse_paragraph(line):
    return f'<p>{parse_inline(line)}</p>'


def parse_inline(text):
    text = re.sub(r'__(.*?)__', r'<strong>\1</strong>', text)
    text = re.sub(r'_(.*?)_', r'<em>\1</em>', text)
    return text
