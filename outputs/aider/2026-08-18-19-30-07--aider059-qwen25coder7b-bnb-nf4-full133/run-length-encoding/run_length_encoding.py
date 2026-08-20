def decode(string):
    result = []
    i = 0
    while i < len(string):
        if string[i].isdigit():
            count = 0
            # Read the count
            while i < len(string) and string[i].isdigit():
                count = count * 10 + int(string[i])
                i += 1
            char = string[i]
            result.append(char * count)
        else:
            result.append(string[i])
            i += 1
    return ''.join(result)


def encode(string):
    if not string:
        return ""

    encoded = []
    count = 1
    prev_char = string[0]

    for char in string[1:]:
        if char == prev_char:
            count += 1
        else:
            encoded.append(str(count) if count > 1 else '')
            encoded.append(prev_char)
            count = 1
            prev_char = char

    encoded.append(str(count) if count > 1 else '')
    encoded.append(prev_char)

    return ''.join(encoded)
