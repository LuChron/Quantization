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

    def animal_line(animal):
        lines = []
        if animal == "spider":
            lines.append("It wriggled and jiggled and tickled inside her.")
        elif animal == "bird":
            lines.append("How absurd to swallow a bird!")
        elif animal == "cat":
            lines.append("Imagine that, to swallow a cat!")
        elif animal == "dog":
            lines.append("What a hog, to swallow a dog!")
        elif animal == "goat":
            lines.append("Just opened her throat and swallowed a goat!")
        elif animal == "cow":
            lines.append("I don't know how she swallowed a cow!")
        elif animal == "horse":
            lines.append("She's dead, of course!")

        if animal != "fly":
            lines.append(f"She swallowed the {animal} to catch the {animals[animals.index(animal) - 1]}")

        return lines

    verses = []
    for i in range(start_verse - 1, end_verse):
        verse = ["I know an old lady who swallowed a " + animals[i]]
        verse.extend(animal_line(animals[i]))
        if i < end_verse - 1:
            verse.append("I don't know why she swallowed the fly. Perhaps she'll die.")
        else:
            verse.append("I don't know why she swallowed the " + animals[i] + ". Perhaps she'll die.")

        verses.append("\n".join(verse))

    return verses
