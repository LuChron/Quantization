import re

def parse(markdown):
    lines = markdown.split('\n')
    result = []
    current_list = []

    for line in lines:
        if line.startswith('###### '):
            if current_list:
                result.append(parse_list(current_list))
                current_list = []
            result.append(parse_header(line, 6))
        elif line.startswith('##### '):
            if current_list:
                result.append(parse_list(current_list))
                current_list = []
            result.append(parse_header(line, 5))
        elif line.startswith('#### '):
            if current_list:
                result.append(parse_list(current_list))
                current_list = []
            result.append(parse_header(line, 4))
        elif line.startswith('### '):
            if current_list:
                result.append(parse_list(current_list))
                current_list = []
            result.append(parse_header(line, 3))
        elif line.startswith('## '):
            if current_list:
                result.append(parse_list(current_list))
                current_list = []
            result.append(parse_header(line, 2))
        elif line.startswith('# '):
            if current_list:
                result.append(parse_list(current_list))
                current_list = []
            result.append(parse_header(line, 1))
        elif line.startswith('* '):
            current_list.append(parse_list_item(line))
        else:
            if current_list:
                result.append(parse_list(current_list))
                current_list = []
            result.append(parse_paragraph(line))

    if current_list:
        result.append(parse_list(current_list))

    return ''.join(result)


def parse_header(line, level):
    return f'<h{level}>{line[level:].strip()}</h{level}>'


def parse_list_item(line):
    return f'<li>{parse_inline_elements(line[2:].strip())}</li>'


def parse_paragraph(line):
    return f'<p>{parse_inline_elements(line.strip())}</p>'


def parse_inline_elements(text):
    text = re.sub(r'__(.*?)__', r'<strong>\1</strong>', text)
    text = re.sub(r'_(.*?)_', r'<em>\1</em>', text)
    return text


def parse_list(items):
    return f'<ul>{"".join(items)}</ul>'
