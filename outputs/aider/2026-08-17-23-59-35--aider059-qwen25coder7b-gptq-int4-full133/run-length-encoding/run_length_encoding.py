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
        char = string[i] if i < len(string) else ''
        i += 1
        # Append the repeated character to the result
        decoded.append(char * int(count) if count else char)
    return ''.join(decoded)


def encode(string):
    encoded = []
    i = 0
    while i < len(string):
        count = 1
        # Count consecutive occurrences of the current character
        while i + 1 < len(string) and string[i] == string[i + 1]:
            i += 1
            count += 1
        # Append count and character to the result
        encoded.append(str(count) if count > 1 else '') + string[i]
        i += 1
    return ''.join(encoded)
