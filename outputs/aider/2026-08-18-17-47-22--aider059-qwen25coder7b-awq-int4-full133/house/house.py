def recite(start_verse, end_verse):
    items = [
        "the horse and the hound and the horn",
        "that belonged to the farmer sowing his corn",
        "that kept the rooster that crowed in the morn",
        "that woke the priest all shaven and shorn",
        "that married the man all tattered and torn",
        "that kissed the maiden all forlorn",
        "that milked the cow with the crumpled horn",
        "that tossed the dog",
        "that worried the cat",
        "that killed the rat",
        "that ate the malt",
        "that lay in the house that Jack built"
    ]

    def verse(n):
        if n == 0:
            return f"This is the {items[n]}.\n"
        else:
            return f"This is the {items[n]} that {verb(items[n])} the {verse(n - 1).strip().split()[-1]}.\n"

    def verb(item):
        if item.startswith("the"):
            return "belonged to"
        elif item.startswith("that"):
            return "kept"
        elif item.startswith("rooster"):
            return "crowed in the morn"
        elif item.startswith("priest"):
            return "woke"
        elif item.startswith("man"):
            return "married"
        elif item.startswith("maiden"):
            return "kissed"
        elif item.startswith("cow"):
            return "milked"
        elif item.startswith("dog"):
            return "tossed"
        elif item.startswith("cat"):
            return "worried"
        elif item.startswith("rat"):
            return "killed"
        elif item.startswith("malt"):
            return "ate"
        elif item.startswith("house"):
            return "lay in"

    return [verse(i) for i in range(start_verse - 1, end_verse)]

# Example usage:
# print(recite(1, 1))
# print(recite(2, 2))
# print(recite(1, 3))
