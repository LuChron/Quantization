def recite(start_verse, end_verse):
    verses = [
        ("fly", ["I don't know why she swallowed the fly. Perhaps she'll die."]),
        ("spider", ["It wriggled and jiggled and tickled inside her.", "She swallowed the spider to catch the fly."]),
        ("bird", ["How absurd to swallow a bird!", "She swallowed the bird to catch the spider that wriggled and jiggled and tickled inside her.", "She swallowed the spider to catch the fly."]),
        ("cat", ["Imagine that, to swallow a cat!", "She swallowed the cat to catch the bird.", "She swallowed the bird to catch the spider that wriggled and jiggled and tickled inside her.", "She swallowed the spider to catch the fly."]),
        ("dog", ["What a hog, to swallow a dog!", "She swallowed the dog to catch the cat.", "She swallowed the cat to catch the bird.", "She swallowed the bird to catch the spider that wriggled and jiggled and tickled inside her.", "She swallowed the spider to catch the fly."]),
        ("goat", ["Just opened her throat and swallowed a goat!", "She swallowed the goat to catch the dog.", "She swallowed the dog to catch the cat.", "She swallowed the cat to catch the bird.", "She swallowed the bird to catch the spider that wriggled and jiggled and tickled inside her.", "She swallowed the spider to catch the fly."]),
        ("cow", ["I don't know how she swallowed a cow!", "She swallowed the cow to catch the goat.", "She swallowed the goat to catch the dog.", "She swallowed the dog to catch the cat.", "She swallowed the cat to catch the bird.", "She swallowed the bird to catch the spider that wriggled and jiggled and tickled inside her.", "She swallowed the spider to catch the fly."]),
        ("horse", ["She's dead, of course!", "She swallowed the horse to catch the cow.", "She swallowed the cow to catch the goat.", "She swallowed the goat to catch the dog.", "She swallowed the dog to catch the cat.", "She swallowed the cat to catch the bird.", "She swallowed the bird to catch the spider that wriggled and jiggled and tickled inside her.", "She swallowed the spider to catch the fly."])
    ]

    result = []
    for i in range(start_verse - 1, end_verse):
        verse_parts = [f"I know an old lady who swallowed a {verses[i][0]}."]
        for j in range(i, -1, -1):
            verse_parts.extend(verses[j][1])
        result.append(" ".join(verse_parts))

    return result
