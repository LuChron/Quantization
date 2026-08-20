from collections import defaultdict

def create_houses():
    houses = defaultdict(dict)
    colors = ['red', 'green', 'ivory', 'yellow', 'blue']
    nationalities = ['Englishman', 'Spaniard', 'Ukrainian', 'Norwegian', 'Japanese']
    pets = ['dog', 'snail', 'fox', 'horse', 'zebra']
    drinks = ['coffee', 'tea', 'milk', 'orange_juice', 'water']
    hobbies = ['dancing', 'painting', 'reading', 'football', 'chess']

    for i, color in enumerate(colors):
        houses[color]['color'] = color
        houses[color]['nationality'] = None
        houses[color]['pet'] = None
        houses[color]['drink'] = None
        houses[color]['hobby'] = None

    for i, nationality in enumerate(nationalities):
        houses[f'house_{i+1}']['nationality'] = nationality

    for i, pet in enumerate(pets):
        houses[f'house_{i+1}']['pet'] = pet

    for i, drink in enumerate(drinks):
        houses[f'house_{i+1}']['drink'] = drink

    for i, hobby in enumerate(hobbies):
        houses[f'house_{i+1}']['hobby'] = hobby

    return houses

def assign_values(house, key, value):
    house[key] = value

def check_constraints(houses):
    # Constraint 1: The Englishman lives in the red house.
    if houses['red']['nationality'] != 'Englishman':
        return False

    # Constraint 2: The Spaniard owns the dog.
    if houses['house_1']['nationality'] != 'Spaniard' or houses['house_1']['pet'] != 'dog':
        return False

    # Constraint 3: The person in the green house drinks coffee.
    if houses['green']['drink'] != 'coffee':
        return False

    # Constraint 4: The Ukrainian drinks tea.
    if houses['house_3']['drink'] != 'tea':
        return False

    # Constraint 5: The green house is immediately to the right of the ivory house.
    if houses['green']['color'] != 'green' or houses['ivory']['color'] != 'ivory' or houses['green']['number'] != houses['ivory']['number'] + 1:
        return False

    # Constraint 6: The snail owner likes to go dancing.
    if houses['house_2']['pet'] != 'snail' or houses['house_2']['hobby'] != 'dancing':
        return False

    # Constraint 7: The person in the yellow house is a painter.
    if houses['yellow']['hobby'] != 'painting':
        return False

    # Constraint 8: The person in the middle house drinks milk.
    if houses['house_3']['drink'] != 'milk':
        return False

    # Constraint 9: The Norwegian lives in the first house.
    if houses['house_1']['nationality'] != 'Norwegian':
        return False

    # Constraint 10: The person who enjoys reading lives in the house next to the person with the fox.
    if abs(houses['house_1']['hobby'].index('reading') - houses['house_1']['pet'].index('fox')) != 1:
        return False

    # Constraint 11: The painter's house is next to the house with the horse.
    if abs(houses['house_1']['hobby'].index('painting') - houses['house_1']['pet'].index('horse')) != 1:
        return False

    # Constraint 12: The person who plays football drinks orange juice.
    if houses['house_1']['hobby'] != 'football' or houses['house_1']['drink'] != 'orange_juice':
        return False

    # Constraint 13: The Japanese person plays chess.
    if houses['house_1']['nationality'] != 'Japanese' or houses['house_1']['hobby'] != 'chess':
        return False

    # Constraint 14: The Norwegian lives next to the blue house.
    if abs(houses['house_1']['nationality'].index('Norwegian') - houses['house_1']['color'].index('blue')) != 1:
        return False

    return True

def solve_zebra_puzzle():
    houses = create_houses()
    for color in houses:
        for key in houses[color]:
            if houses[color][key] is None:
                for value in [houses[color][key]]:
                    assign_values(houses[color], key, value)
                    if check_constraints(houses):
                        solve_zebra_puzzle()
                    else:
                        assign_values(houses[color], key, None)

    return houses

def drinks_water(houses):
    for house in houses.values():
        if house['drink'] == 'water':
            return house['nationality']

def owns_zebra(houses):
    for house in houses.values():
        if house['pet'] == 'zebra':
            return house['nationality']

if __name__ == '__main__':
    houses = solve_zebra_puzzle()
    print("Who drinks water?", drinks_water(houses))
    print("Who owns the zebra?", owns_zebra(houses))
