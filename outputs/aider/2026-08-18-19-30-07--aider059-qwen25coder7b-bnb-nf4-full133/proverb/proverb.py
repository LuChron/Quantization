def proverb(*args, qualifier=None):
    if not args:
        return []

    proverbs = []
    for i in range(len(args) - 1):
        proverbs.append(f"For want of a {args[i]} the {args[i + 1]} was lost.")

    # Add the final verse with the qualifier if provided
    if qualifier:
        proverbs.append(f"And all for the want of a {qualifier} {args[0]}.")
    else:
        proverbs.append(f"And all for the want of a {args[0]}.")

    return proverbs
