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

    def construct_verse(animal_index):
        verse = f"I know an old lady who swallowed a {animals[animal_index][0]}.\n"
        if animal_index > 0:
            verse += animals[animal_index][1] + "\n"
            for i in range(animal_index - 1, -1, -1):
                verse += f"She swallowed the {animals[i][0]} to catch the {animals[i+1][0]}.\n"
        return verse

    verses = []
    for i in range(start_verse - 1, end_verse):
        verses.append(construct_verse(i))

    # Add the final line only once
    if start_verse <= len(animals):
        verses[-1] += "I don't know why she swallowed the fly. Perhaps she'll die."

    return verses
