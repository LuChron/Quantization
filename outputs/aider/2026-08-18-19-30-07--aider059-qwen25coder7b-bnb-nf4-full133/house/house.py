def recite(start_verse, end_verse):
    items = [
        ("house", "Jack built"),
        ("malt", "lay in the house that Jack built"),
        ("rat", "ate the malt that lay in the house that Jack built"),
        ("cat", "killed the rat that ate the malt that lay in the house that Jack built"),
        ("dog", "worried the cat that killed the rat that ate the malt that lay in the house that Jack built"),
        ("cow with the crumpled horn", "tossed the dog that worried the cat that killed the rat that ate the malt that lay in the house that Jack built"),
        ("maiden all forlorn", "kissed the maiden all forlorn that milked the cow with the crumpled horn that tossed the dog that worried the cat that killed the rat that ate the malt that lay in the house that Jack built"),
        ("man all tattered and torn", "married the man all tattered and torn that kissed the maiden all forlorn that milked the cow with the crumpled horn that tossed the dog that worried the cat that killed the rat that ate the malt that lay in the house that Jack built"),
        ("priest all shaven and shorn", "woke the priest all shaven and shorn that married the man all tattered and torn that kissed the maiden all forlorn that milked the cow with the crumpled horn that tossed the dog that worried the cat that killed the rat that ate the malt that lay in the house that Jack built"),
        ("rooster that crowed in the morn", "married the man all tattered and torn that kissed the maiden all forlorn that milked the cow with the crumpled horn that tossed the dog that worried the cat that killed the rat that ate the malt that lay in the house that Jack built"),
        ("farmer sowing his corn", "kept the rooster that crowed in the morn that woke the priest all shaven and shorn that married the man all tattered and torn that kissed the maiden all forlorn that milked the cow with the crumpled horn that tossed the dog that worried the cat that killed the rat that ate the malt that lay in the house that Jack built"),
        ("horse and the hound and the horn", "belonged to the farmer sowing his corn that kept the rooster that crowed in the morn that woke the priest all shaven and shorn that married the man all tattered and torn that kissed the maiden all forlorn that milked the cow with the crumpled horn that tossed the dog that worried the cat that killed the rat that ate the malt that lay in the house that Jack built")
    ]

    result = []
    for i in range(start_verse - 1, end_verse):
        verse = "This is the " + items[i][0]
        for j in range(i, -1, -1):
            verse += "\n" + items[j][1]
        verse += "."
        result.append(verse)

    return result
