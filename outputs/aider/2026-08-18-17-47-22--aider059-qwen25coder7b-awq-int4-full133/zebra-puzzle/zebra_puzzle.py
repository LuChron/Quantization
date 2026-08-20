from typing import Dict, List, Optional

def create_houses() -> List[Dict[str, str]]:
    colors = ['red', 'green', 'ivory', 'yellow', 'blue']
    nationalities = ['Englishman', 'Spaniard', 'Ukrainian', 'Norwegian', 'Japanese']
    pets = ['dog', 'snail', 'fox', 'horse', 'zebra']
    drinks = ['coffee', 'tea', 'milk', 'orange juice', 'water']
    hobbies = ['dancing', 'painting', 'reading', 'football', 'chess']

    houses = []
    for i in range(5):
        houses.append({
            'color': colors[i],
            'nationality': nationalities[i],
            'pet': pets[i],
            'drink': drinks[i],
            'hobby': hobbies[i]
        })

    return houses

def assign_values(houses: List[Dict[str, str]]) -> None:
    # Assign values to each variable based on the constraints
    for i in range(5):
        if houses[i]['color'] == 'green':
            houses[i]['drink'] = 'coffee'
        elif houses[i]['color'] == 'ivory':
            houses[i]['drink'] = 'milk'
        elif houses[i]['color'] == 'yellow':
            houses[i]['hobby'] = 'painting'
        elif houses[i]['color'] == 'blue':
            houses[i]['hobby'] = 'reading'

        if houses[i]['nationality'] == 'Englishman':
            houses[i]['color'] = 'red'
        elif houses[i]['nationality'] == 'Spaniard':
            houses[i]['pet'] = 'dog'
        elif houses[i]['nationality'] == 'Ukrainian':
            houses[i]['drink'] = 'tea'
        elif houses[i]['nationality'] == 'Norwegian':
            houses[i]['color'] = 'blue'
        elif houses[i]['nationality'] == 'Japanese':
            houses[i]['hobby'] = 'chess'

        if houses[i]['pet'] == 'snail':
            houses[i]['hobby'] = 'dancing'
        elif houses[i]['pet'] == 'fox':
            houses[i]['hobby'] = 'reading'
        elif houses[i]['pet'] == 'horse':
            houses[i]['hobby'] = 'painting'
        elif houses[i]['pet'] == 'zebra':
            houses[i]['hobby'] = 'football'

        if houses[i]['drink'] == 'coffee':
            houses[i]['color'] = 'green'
        elif houses[i]['drink'] == 'milk':
            houses[i]['color'] = 'ivory'
        elif houses[i]['drink'] == 'tea':
            houses[i]['nationality'] = 'Ukrainian'
        elif houses[i]['drink'] == 'orange juice':
            houses[i]['hobby'] = 'football'
        elif houses[i]['drink'] == 'water':
            houses[i]['nationality'] = 'Norwegian'

        if houses[i]['hobby'] == 'dancing':
            houses[i]['pet'] = 'snail'
        elif houses[i]['hobby'] == 'painting':
            houses[i]['color'] = 'yellow'
        elif houses[i]['hobby'] == 'reading':
            houses[i]['pet'] = 'fox'
        elif houses[i]['hobby'] == 'football':
            houses[i]['drink'] = 'orange juice'
        elif houses[i]['hobby'] == 'chess':
            houses[i]['nationality'] = 'Japanese'

def drinks_water(houses: List[Dict[str, str]]) -> Optional[str]:
    for house in houses:
        if house['drink'] == 'water':
            return house['nationality']
    return None

def owns_zebra(houses: List[Dict[str, str]]) -> Optional[str]:
    for house in houses:
        if house['pet'] == 'zebra':
            return house['nationality']
    return None

def main():
    houses = create_houses()
    assign_values(houses)
    print("Nationality who drinks water:", drinks_water(houses))
    print("Nationality who owns the zebra:", owns_zebra(houses))

if __name__ == "__main__":
    main()
