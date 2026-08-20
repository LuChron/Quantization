import re

def parse(markdown):
    lines = markdown.split('\n')
    result = []
    current_list = None

    for line in lines:
        parsed_line = parse_line(line)
        if current_list and parsed_line.startswith('<li>'):
            current_list.append(parsed_line)
        elif current_list:
            result.append('</ul>')
            current_list = None
        if parsed_line.startswith('<ul') or parsed_line.startswith('<ol'):
            current_list = [parsed_line]
        else:
            result.append(parsed_line)

    if current_list:
        result.append('</ul>')

    return ''.join(result)


def parse_line(line):
    line = parse_headers(line)
    line = parse_lists(line)
    line = parse_paragraphs(line)
    return line


def parse_headers(line):
    header_match = re.match(r'#+', line)
    if header_match:
        level = len(header_match.group())
        text = line[level:].strip()
        return f'<h{level}>{text}</h{level}>'
    return line


def parse_lists(line):
    list_match = re.match(r'\* (.+)', line)
    if list_match:
        item = list_match.group(1)
        item = parse_emphasis(item)
        return f'<li>{item}</li>'
    return line


def parse_paragraphs(line):
    if not line.strip():
        return '<p></p>'
    return f'<p>{line}</p>'


def parse_emphasis(text):
    # Replace __...__ with <strong>...</strong>
    text = re.sub(r'__(.*?)__', r'<strong>\1</strong>', text)
    # Replace _..._ with <em>...</em>
    text = re.sub(r'_(.*?)_', r'<em>\1</em>', text)
    return text
