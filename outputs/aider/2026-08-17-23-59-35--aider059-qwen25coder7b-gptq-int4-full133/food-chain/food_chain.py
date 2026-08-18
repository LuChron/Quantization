def recite(start_verse, end_verse):
    verses = [
        ("fly", "I don't know why she swallowed the fly. Perhaps she'll die."),
        ("spider", "It wriggled and jiggled and tickled inside her."),
        ("bird", "How absurd to swallow a bird!"),
        ("cat", "Imagine that, to swallow a cat!"),
        ("dog", "What a hog, to swallow a dog!"),
        ("goat", "Just opened her throat and swallowed a goat!"),
        ("cow", "I don't know how she swallowed a cow!"),
        ("horse", "She's dead, of course!")
    ]

    def verse(n):
        lines = []
        lines.append(f"I know an old lady who swallowed a {verses[n][0]}")
        if n > 0:
            for i in range(n, 0, -1):
                lines.append(f"She swallowed the {verses[i][0]} to catch the {verses[i-1][0]}")
                if i > 1:
                    lines.append(verses[i-1][1])
        lines.append(verses[n][1])
        return "\n".join(lines)

    return [verse(i) for i in range(start_verse - 1, end_verse)]
