def recite(start_verse, end_verse):
    animals = [
        ("fly", ""),
        ("spider", "It wriggled and jiggled and tickled inside her."),
        ("bird", "How absurd to swallow a bird!"),
        ("cat", "Imagine that, to swallow a cat!"),
        ("dog", "What a hog, to swallow a dog!"),
        ("goat", "Just opened her throat and swallowed a goat!"),
        ("cow", "I don't know how she swallowed a cow!"),
        ("horse", "She's dead, of course!")
    ]

    def verse(animal_index):
        lines = []
        for i in range(animal_index + 1):
            lines.append(f"I know an old lady who swallowed a {animals[i][0]}")
            if i > 0:
                lines.append(animals[i][1])
                for j in range(i - 1, -1, -1):
                    lines.append(f"She swallowed the {animals[j][0]} to catch the {animals[j+1][0]}")
                lines.append("I don't know why she swallowed the fly. Perhaps she'll die.")
        return "\n".join(lines)

    return [verse(i) for i in range(start_verse - 1, end_verse)]
