def proverb(items, qualifier=None):
    proverbs = []
    for i in range(len(items) - 1):
        proverbs.append(f"For want of a {items[i]} the {items[i + 1]} was lost.")
    
    if qualifier:
        proverbs.append(f"And all for the want of a {qualifier} {items[0]}.")
    else:
        proverbs.append(f"And all for the want of a {items[0]}.")
    
    return '\n'.join(proverbs)

# Example usage:
# result = proverb(["nail", "shoe", "horse", "rider"], qualifier="horseshoe")
# print(result)
