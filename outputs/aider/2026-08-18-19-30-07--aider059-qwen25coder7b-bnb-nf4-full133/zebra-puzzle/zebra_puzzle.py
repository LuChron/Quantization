from itertools import permutations

def create_constraints():
    colors = ['red', 'green', 'ivory', 'yellow', 'blue']
    nations = ['Englishman', 'Spaniard', 'Ukrainian', 'Norwegian', 'Japanese']
    pets = ['dog', 'snail', 'fox', 'horse', 'zebra']
    drinks = ['coffee', 'tea', 'milk', 'orange juice', 'water']
    hobbies = ['dancing', 'painting', 'reading', 'football', 'chess']

    constraints = [
        lambda c, n, p, d, h: c.index('red') == n.index('Englishman'),
        lambda c, n, p, d, h: n.index('Spaniard') == p.index('dog'),
        lambda c, n, p, d, h: c.index('green') == d.index('coffee'),
        lambda c, n, p, d, h: n.index('Ukrainian') == d.index('tea'),
        lambda c, n, p, d, h: abs(c.index('green') - c.index('ivory')) == 1,
        lambda c, n, p, d, h: h.index('dancing') == p.index('snail'),
        lambda c, n, p, d, h: c.index('yellow') == p.index('painter'),
        lambda c, n, p, d, h: n.index('middle') == d.index('milk'),
        lambda c, n, p, d, h: n.index('first') == n.index('Norwegian'),
        lambda c, n, p, d, h: abs(n.index('reading') - n.index('fox')) == 1,
        lambda c, n, p, d, h: abs(p.index('horse') - p.index('painter')) == 1,
        lambda c, n, p, d, h: n.index('football') == d.index('orange juice'),
        lambda c, n, p, d, h: n.index('Japanese') == h.index('chess'),
        lambda c, n, p, d, h: abs(n.index('Norwegian') - c.index('blue')) == 1
    ]

    return colors, nations, pets, drinks, hobbies, constraints

def satisfies_all(house_order, constraints):
    for constraint in constraints:
        if not constraint(*house_order):
            return False
    return True

def zebra_puzzle():
    colors, nations, pets, drinks, hobbies, constraints = create_constraints()

    for (c, n, p, d, h) in permutations(colors), permutations(nations), permutations(pets), permutations(drinks), permutations(hobbies):
        if satisfies_all((c, n, p, d, h), constraints):
            return n[c.index('middle')], p[c.index('zebra')]
    return None, None

def drinks_water():
    _, who_drinks_water = zebra_puzzle()
    return who_drinks_water

if __name__ == '__main__':
    who_drinks_water, who_owns_zebra = zebra_puzzle()
    print(f"The person who drinks water is: {who_drinks_water}")
    print(f"The person who owns the zebra is: {who_owns_zebra}")
