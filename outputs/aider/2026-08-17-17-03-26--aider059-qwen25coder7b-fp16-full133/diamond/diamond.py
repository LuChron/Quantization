def rows(letter):
    if not letter.isalpha() or len(letter) != 1:
        raise ValueError("Input must be a single alphabetic character")

    letter = letter.upper()
    n = ord(letter) - ord('A')
    diamond = []

    # Upper half of the diamond
    for i in range(n + 1):
        row = [' '] * (2 * n + 1)
        row[n - i] = chr(ord('A') + i)
        row[n + i] = chr(ord('A') + i)
        diamond.append(''.join(row))

    # Lower half of the diamond (excluding the middle row)
    for i in range(n - 1, -1, -1):
        row = [' '] * (2 * n + 1)
        row[n - i] = chr(ord('A') + i)
        row[n + i] = chr(ord('A') + i)
        diamond.append(''.join(row))

    return diamond
