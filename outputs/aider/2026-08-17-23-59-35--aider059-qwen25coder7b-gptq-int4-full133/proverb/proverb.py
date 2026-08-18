def proverb(**kwargs):
    items = kwargs.get('items', [])
    qualifier = kwargs.get('qualifier')

    if not items:
        return []

    proverbs = []
    for i in range(len(items) - 1):
        proverbs.append(f"For want of a {items[i]} the {items[i + 1]} was lost.")

    # Add the last verse with the optional qualifier
    if qualifier:
        proverbs.append(f"And all for the want of a {qualifier} {items[0]}.")
    else:
        proverbs.append(f"And all for the want of a {items[0]}.")

    return proverbs
