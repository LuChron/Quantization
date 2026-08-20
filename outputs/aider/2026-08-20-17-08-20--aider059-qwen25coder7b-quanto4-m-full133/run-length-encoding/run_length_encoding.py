def decode(string):
    result = []
    i = 0
    while i < len(string):
        count = ''
        # Extract the count part
        while i < len(string) and string[i].isdigit():
            count += string[i]
            i += 1
        # Extract the character part
        char = string[i]
        i += 1
        # Append the character repeated 'count' times to the result
        result.append(char * int(count) if count else char)
    return ''.join(result)


def encode(string):
    if not string:
        return ""

    result = []
    count = 1
    prev_char = string[0]

    for char in string[1:]:
        if char == prev_char:
            count += 1
        else:
            result.append(str(count) + prev_char if count > 1 else prev_char)
            count = 1
            prev_char = char

    # Append the last group
    result.append(str(count) + prev_char if count > 1 else prev_char)

    return ''.join(result)
