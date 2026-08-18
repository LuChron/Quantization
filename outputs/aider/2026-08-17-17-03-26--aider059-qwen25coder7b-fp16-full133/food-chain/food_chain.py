def recite(start_verse, end_verse):
    animals = [
        "fly",
        "spider",
        "bird",
        "cat",
        "dog",
        "goat",
        "cow",
        "horse"
    ]

    lines = [
        "I know an old lady who swallowed a {}.",
        "It wriggled and jiggled and tickled inside her.",
        "She swallowed the {} to catch the {}.{}",
        "I don't know why she swallowed the fly. Perhaps she'll die."
    ]

    def construct_verses(animals, lines):
        verses = []
        for i in range(len(animals)):
            verse = []
            verse.append(lines[0].format(animals[i]))
            if i > 0:
                verse.append(lines[1])
                for j in range(i - 1, -1, -1):
                    if j == 0:
                        verse.append(lines[2].format(animals[j], animals[i], ""))
                    else:
                        verse.append(lines[2].format(animals[j], "that wriggled and jiggled and tickled inside her", ""))
            verse.append(lines[3])
            verses.append("\n".join(verse))
        return verses

    verses = construct_verses(animals, lines)
    return verses[start_verse - 1:end_verse]
