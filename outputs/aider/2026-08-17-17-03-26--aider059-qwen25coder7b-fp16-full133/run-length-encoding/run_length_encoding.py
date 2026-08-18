def decode(string):
    decoded = []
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
        decoded.append(char * int(count) if count else char)
    return ''.join(decoded)


def encode(string):
    encoded = []
    count = 1
    prev_char = string[0] if string else ''

    for char in string[1:]:
        if char == prev_char:
            count += 1
        else:
            encoded.append(str(count) + prev_char if count > 1 else prev_char)
            count = 1
            prev_char = char

    # Append the last group
    encoded.append(str(count) + prev_char if count > 1 else prev_char)

    return ''.join(encoded)
