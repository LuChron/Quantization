def recite(start_verse, end_verse):
    days = ["first", "second", "third", "fourth", "fifth", "sixth", 
            "seventh", "eighth", "ninth", "tenth", "eleventh", "twelfth"]
    
    gifts = [
        "a partridge in a pear tree.",
        "two turtle doves, and a partridge in a pear tree.",
        "three french hens, two turtle doves, and a partridge in a pear tree.",
        "four calling birds, three french hens, two turtle doves, and a partridge in a pear tree.",
        "five gold rings, four calling birds, three french hens, two turtle doves, and a partridge in a pear tree.",
        "six geese-a-laying, five gold rings, four calling birds, three french hens, two turtle doves, and a partridge in a pear tree.",
        "seven swans-a-swimming, six geese-a-laying, five gold rings, four calling birds, three french hens, two turtle doves, and a partridge in a pear tree.",
        "eight maids-a-milking, seven swans-a-swimming, six geese-a-laying, five gold rings, four calling birds, three french hens, two turtle doves, and a partridge in a pear tree.",
        "nine ladies dancing, eight maids-a-milking, seven swans-a-swimming, six geese-a-laying, five gold rings, four calling birds, three french hens, two turtle doves, and a partridge in a pear tree.",
        "ten lords-a-leaping, nine ladies dancing, eight maids-a-milking, seven swans-a-swimming, six geese-a-laying, five gold rings, four calling birds, three french hens, two turtle doves, and a partridge in a pear tree.",
        "eleven pipers piping, ten lords-a-leaping, nine ladies dancing, eight maids-a-milking, seven swans-a-swimming, six geese-a-laying, five gold rings, four calling birds, three french hens, two turtle doves, and a partridge in a pear tree.",
        "twelve drummers drumming, eleven pipers piping, ten lords-a-leaping, nine ladies dancing, eight maids-a-milking, seven swans-a-swimming, six geese-a-laying, five gold rings, four calling birds, three french hens, two turtle doves, and a partridge in a pear tree."
    ]
    
    result = []
    for i in range(start_verse - 1, end_verse):
        verse = f"On the {days[i].capitalize()} day of Christmas my true love gave to me:"
        verse += "\n".join([gift.capitalize() for gift in gifts[:i+1]])
        result.append(verse)
    
    return result
