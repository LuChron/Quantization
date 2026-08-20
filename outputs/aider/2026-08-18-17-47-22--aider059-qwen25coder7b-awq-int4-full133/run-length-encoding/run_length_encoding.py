def decode(string):
    result = []
    i = 0
    while i < len(string):
        if string[i].isdigit():
            count = 0
            while i < len(string) and string[i].isdigit():
                count = count * 10 + int(string[i])
                i += 1
            result.append(string[i] * count)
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
            if count > 1:
                encoded.append(str(count))
            encoded.append(prev_char)
            count = 1
            prev_char = char
    
    if count > 1:
        encoded.append(str(count))
    encoded.append(prev_char)
    
    return ''.join(encoded)
