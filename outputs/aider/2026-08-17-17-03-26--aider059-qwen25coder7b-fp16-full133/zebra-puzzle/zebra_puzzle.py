from collections import defaultdict

def create_houses():
    colors = ['red', 'green', 'ivory', 'yellow', 'blue']
    nationalities = ['Englishman', 'Spaniard', 'Ukrainian', 'Norwegian', 'Japanese']
    pets = ['dog', 'snail', 'fox', 'horse', 'zebra']
    drinks = ['coffee', 'tea', 'milk', 'orange juice', 'water']
    hobbies = ['dancing', 'painting', 'reading', 'football', 'chess']

    houses = []
    for i in range(5):
        house = {
            'color': colors[i],
            'nationality': None,
            'pet': None,
            'drink': None,
            'hobby': None
        }
        houses.append(house)

    return houses

def assign_values(houses, variable, value):
    for house in houses:
        if house[variable] is None:
            house[variable] = value
            break

def remove_value(houses, variable, value):
    for house in houses:
        if house[variable] == value:
            house[variable] = None
            break

def is_consistent(houses, variable, value):
    for house in houses:
        if house[variable] == value:
            continue
        if house['color'] == houses[(houses.index(house) + 1) % len(houses)]['color']:
            return False
        if abs(houses.index(house) - (houses.index(house) + 1) % len(houses)) == 1:
            if house['nationality'] == 'Norwegian':
                if houses[(houses.index(house) + 1) % len(houses)]['color'] != 'blue':
                    return False
            elif house['color'] == 'blue':
                if houses[(houses.index(house) + 1) % len(houses)]['nationality'] != 'Norwegian':
                    return False
            if house['pet'] == 'fox':
                if houses[(houses.index(house) + 1) % len(houses)]['hobby'] != 'reading':
                    return False
            elif house['hobby'] == 'reading':
                if houses[(houses.index(house) + 1) % len(houses)]['pet'] != 'fox':
                    return False
            if house['pet'] == 'horse':
                if houses[(houses.index(house) + 1) % len(houses)]['hobby'] != 'painting':
                    return False
            elif house['hobby'] == 'painting':
                if houses[(houses.index(house) + 1) % len(houses)]['pet'] != 'horse':
                    return False
            if house['drink'] == 'orange juice':
                if houses[(houses.index(house) + 1) % len(houses)]['hobby'] != 'football':
                    return False
            elif house['hobby'] == 'football':
                if houses[(houses.index(house) + 1) % len(houses)]['drink'] != 'orange juice':
                    return False
    return True

def backtrack(houses, variable_index):
    if variable_index == len(houses):
        return True

    variable = list(houses[variable_index].keys())[0]
    domain = ['red', 'green', 'ivory', 'yellow', 'blue', 'Englishman', 'Spaniard', 'Ukrainian', 'Norwegian', 'Japanese', 'dog', 'snail', 'fox', 'horse', 'zebra', 'coffee', 'tea', 'milk', 'orange juice', 'water', 'dancing', 'painting', 'reading', 'football', 'chess']

    for value in domain:
        if is_consistent(houses, variable, value):
            assign_values(houses, variable, value)
            if backtrack(houses, variable_index + 1):
                return True
            remove_value(houses, variable, value)

    return False

def solve_zebra_puzzle():
    houses = create_houses()
    backtrack(houses, 0)

    for house in houses:
        if house['drink'] == 'water':
            return f"The resident who drinks water is the {house['nationality']}."

    return "No solution found."

def drinks_water():
    return solve_zebra_puzzle()

def owns_zebra():
    return solve_zebra_puzzle().replace("drinks", "owns").replace("water", "zebra")
