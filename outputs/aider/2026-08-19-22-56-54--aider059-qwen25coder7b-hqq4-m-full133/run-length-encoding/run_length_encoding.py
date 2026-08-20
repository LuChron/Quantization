def decode(string):
    decoded = []
    i = 0
    while i < len(string):
        if string[i].isdigit():
            start = i
            while i + 1 < len(string) and string[i + 1].isdigit():
                i += 1
            count = int(string[start:i + 1])
            i += 1
            char = string[i]
            decoded.append(char * count)
        else:
            decoded.append(string[i])
            i += 1
    return ''.join(decoded)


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
            if count > 1:
                encoded.append(str(count))
            encoded.append(prev_char)
            count = 1
            prev_char = char

    if count > 1:
        encoded.append(str(count))
    encoded.append(prev_char)

    return ''.join(encoded)
