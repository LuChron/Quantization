from collections import defaultdict

def create_houses():
    colors = ['red', 'green', 'ivory', 'yellow', 'blue']
    nationalities = ['Englishman', 'Spaniard', 'Ukrainian', 'Norwegian', 'Japanese']
    pets = ['dog', 'snail', 'fox', 'horse', 'zebra']
    beverages = ['coffee', 'tea', 'milk', 'orange juice', 'water']
    hobbies = ['dancing', 'painting', 'reading', 'football', 'chess']

    houses = []
    for i in range(5):
        house = {
            'color': colors[i],
            'nationality': None,
            'pet': None,
            'beverage': None,
            'hobby': None
        }
        houses.append(house)

    return houses

def assign_values(houses, domain, key):
    for i, house in enumerate(houses):
        if house[key] is None:
            house[key] = domain[i]

def check_constraints(houses):
    # Constraint 1: The Englishman lives in the red house.
    if houses[0]['nationality'] != 'Englishman' or houses[0]['color'] != 'red':
        return False

    # Constraint 2: The Spaniard owns the dog.
    if houses[1]['nationality'] != 'Spaniard' or houses[1]['pet'] != 'dog':
        return False

    # Constraint 3: The person in the green house drinks coffee.
    if houses[2]['color'] != 'green' or houses[2]['beverage'] != 'coffee':
        return False

    # Constraint 4: The Ukrainian drinks tea.
    if houses[3]['nationality'] != 'Ukrainian' or houses[3]['beverage'] != 'tea':
        return False

    # Constraint 5: The green house is immediately to the right of the ivory house.
    if houses[2]['color'] != 'green' or houses[1]['color'] != 'ivory':
        return False

    # Constraint 6: The snail owner likes to go dancing.
    if houses[3]['pet'] != 'snail' or houses[3]['hobby'] != 'dancing':
        return False

    # Constraint 7: The person in the yellow house is a painter.
    if houses[4]['color'] != 'yellow' or houses[4]['hobby'] != 'painting':
        return False

    # Constraint 8: The person in the middle house drinks milk.
    if houses[2]['beverage'] != 'milk':
        return False

    # Constraint 9: The Norwegian lives in the first house.
    if houses[0]['nationality'] != 'Norwegian':
        return False

    # Constraint 10: The person who enjoys reading lives in the house next to the person with the fox.
    if abs([i for i, h in enumerate(houses) if h['pet'] == 'fox'][0] - [i for i, h in enumerate(houses) if h['hobby'] == 'reading'][0]) != 1:
        return False

    # Constraint 11: The painter's house is next to the house with the horse.
    if abs([i for i, h in enumerate(houses) if h['pet'] == 'horse'][0] - [i for i, h in enumerate(houses) if h['hobby'] == 'painting'][0]) != 1:
        return False

    # Constraint 12: The person who plays football drinks orange juice.
    if houses[4]['hobby'] != 'football' or houses[4]['beverage'] != 'orange juice':
        return False

    # Constraint 13: The Japanese person plays chess.
    if houses[4]['nationality'] != 'Japanese' or houses[4]['hobby'] != 'chess':
        return False

    # Constraint 14: The Norwegian lives next to the blue house.
    if abs([i for i, h in enumerate(houses) if h['nationality'] == 'Norwegian'][0] - [i for i, h in enumerate(houses) if h['color'] == 'blue'][0]) != 1:
        return False

    return True

def solve_zebra_puzzle():
    houses = create_houses()
    domains = {
        'nationality': ['Englishman', 'Spaniard', 'Ukrainian', 'Norwegian', 'Japanese'],
        'color': ['red', 'green', 'ivory', 'yellow', 'blue'],
        'pet': ['dog', 'snail', 'fox', 'horse', 'zebra'],
        'beverage': ['coffee', 'tea', 'milk', 'orange juice', 'water'],
        'hobby': ['dancing', 'painting', 'reading', 'football', 'chess']
    }

    def backtrack(index=0):
        if index == len(list(domains.values())[0]):
            if check_constraints(houses):
                return True
            else:
                return False

        for value in list(domains.values())[index]:
            assign_values(houses, [value], list(domains.keys())[index])
            if backtrack(index + 1):
                return True
            unassign_values(houses, list(domains.keys())[index])

        return False

    def unassign_values(houses, key):
        for house in houses:
            if house[key] is not None:
                house[key] = None

    if backtrack():
        for house in houses:
            print(house)
        return houses
    else:
        return None

def drinks_water():
    houses = solve_zebra_puzzle()
    if houses:
        for house in houses:
            if house['beverage'] == 'water':
                return house['nationality']
    return None

def owns_zebra():
    houses = solve_zebra_puzzle()
    if houses:
        for house in houses:
            if house['pet'] == 'zebra':
                return house['nationality']
    return None
