def recite(start, take=1):
    verses = []
    for i in range(start, start - take, -1):
        if i > 1:
            verses.append(f"{number_to_words(i)} green bottles hanging on the wall,")
            verses.append(f"{number_to_words(i)} green bottles hanging on the wall,")
            verses.append("And if one green bottle should accidentally fall,")
            if i - 1 > 1:
                verses.append(f"There'll be {number_to_words(i - 1)} green bottles hanging on the wall.")
            else:
                verses.append(f"There'll be {number_to_words(i - 1)} green bottle hanging on the wall.")
        elif i == 1:
            verses.append("One green bottle hanging on the wall,")
            verses.append("One green bottle hanging on the wall,")
            verses.append("And if one green bottle should accidentally fall,")
            verses.append("There'll be no green bottles hanging on the wall.")
        verses.append("")  # Add a blank line after each verse except the last one
    return verses[:-1]  # Remove the last empty line

def number_to_words(n):
    words = {
        0: "zero",
        1: "one",
        2: "two",
        3: "three",
        4: "four",
        5: "five",
        6: "six",
        7: "seven",
        8: "eight",
        9: "nine",
        10: "ten"
    }
    return words[n]
