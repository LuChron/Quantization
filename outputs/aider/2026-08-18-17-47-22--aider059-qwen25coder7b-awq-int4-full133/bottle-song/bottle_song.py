def recite(start, take=1):
    verses = []
    for i in range(start, start - take, -1):
        if i > 1:
            verses.append(f"{i} green bottles hanging on the wall,")
            verses.append(f"{i} green bottles hanging on the wall,")
            verses.append(f"And if one green bottle should accidentally fall,")
            if i - 1 > 1:
                verses.append(f"There'll be {i - 1} green bottles hanging on the wall.")
            else:
                verses.append(f"There'll be {i - 1} green bottle hanging on the wall.")
        elif i == 1:
            verses.append("One green bottle hanging on the wall,")
            verses.append("One green bottle hanging on the wall,")
            verses.append(f"And if one green bottle should accidentally fall,")
            if i - 1 == 0:
                verses.append("There'll be no green bottles hanging on the wall.")
            else:
                verses.append(f"There'll be {i - 1} green bottle hanging on the wall.")
    return verses
