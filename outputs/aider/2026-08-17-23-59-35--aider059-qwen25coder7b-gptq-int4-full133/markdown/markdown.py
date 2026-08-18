import re

def parse(markdown):
    lines = markdown.split('\n')
    result = []
    current_list = []

    for line in lines:
        parsed_line = parse_line(line)
        if parsed_line.startswith('<li'):
            current_list.append(parsed_line)
        else:
            if current_list:
                result.append('</ul>')
                current_list = []
            result.append(parsed_line)

    if current_list:
        result.append('</ul>')

    return ''.join(result)


def parse_line(line):
    if re.match('###### (.*)', line):
        return f'<h6>{line[7:]}</h6>'
    elif re.match('##### (.*)', line):
        return f'<h5>{line[6:]}</h5>'
    elif re.match('#### (.*)', line):
        return f'<h4>{line[5:]}</h4>'
    elif re.match('### (.*)', line):
        return f'<h3>{line[4:]}</h3>'
    elif re.match('## (.*)', line):
        return f'<h2>{line[3:]}</h2>'
    elif re.match('# (.*)', line):
        return f'<h1>{line[2:]}</h1>'

    if line.strip().startswith('* '):
        return parse_list_item(line)

    if re.match('<h|<ul|<p|<li', line):
        return line

    return f'<p>{line}</p>'


def parse_list_item(line):
    item = line[2:].strip()
    bold_regex = r'__(.*?)__(?!_)'
    italic_regex = r'_(.*?)_(?!_)'

    # Apply bold first to avoid conflicts with italic
    while re.search(bold_regex, item):
        item = re.sub(bold_regex, r'<strong>\1</strong>', item)

    # Apply italic after bold
    while re.search(italic_regex, item):
        item = re.sub(italic_regex, r'<em>\1</em>', item)

    return f'<li>{item}</li>'
