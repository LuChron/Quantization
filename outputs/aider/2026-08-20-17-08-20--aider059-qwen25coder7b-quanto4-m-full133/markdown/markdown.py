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
                result.extend(current_list)
                result.append('</ul>')
                current_list = []
            result.append(parsed_line)

    if current_list:
        result.extend(current_list)
        result.append('</ul>')

    return '\n'.join(result)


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
    elif re.match(r'\* (.*)', line):
        return parse_list_item(line)
    else:
        return f'<p>{line}</p>'


def parse_list_item(item):
    match = re.match(r'\* (.*)', item)
    if match:
        content = match.group(1)
        bold_matches = re.findall(r'__(.*?)__', content)
        italic_matches = re.findall(r'_(.*?)_', content)
        
        for bold_match in bold_matches:
            content = content.replace(f'__{bold_match}__', f'<strong>{bold_match}</strong>')
        
        for italic_match in italic_matches:
            content = content.replace(f'_{italic_match}_', f'<em>{italic_match}</em>')
        
        return f'<li>{content}</li>'
    return item
