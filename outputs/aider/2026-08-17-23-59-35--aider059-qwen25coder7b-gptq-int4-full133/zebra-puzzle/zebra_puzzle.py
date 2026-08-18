from typing import Dict, List, Optional

def create_houses() -> List[Dict[str, str]]:
    colors = ['red', 'green', 'ivory', 'yellow', 'blue']
    nationalities = ['Englishman', 'Spaniard', 'Ukrainian', 'Norwegian', 'Japanese']
    pets = ['dog', 'snail', 'fox', 'horse', 'zebra']
    drinks = ['coffee', 'tea', 'milk', 'orange juice', 'water']
    hobbies = ['painter', 'dancing', 'reading', 'football', 'chess']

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

def next_to(house1: Dict[str, str], house2: Dict[str, str], houses: List[Dict[str, str]]) -> bool:
    index1 = houses.index(house1)
    index2 = houses.index(house2)
    return abs(index1 - index2) == 1

def solve_zebra_puzzle() -> Optional[List[Dict[str, str]]]:
    houses = create_houses()

    def backtrack(index: int) -> bool:
        if index == 5:
            return True

        current_house = houses[index]

        for key in ['color', 'nationality', 'pet', 'drink', 'hobby']:
            value = current_house[key]
            if value not in [house[key] for house in houses[:index]]:
                current_house[key] = value
                if backtrack(index + 1):
                    return True
                current_house[key] = None

        return False

    if backtrack(0):
        return houses
    else:
        return None

def drinks_water() -> str:
    solution = solve_zebra_puzzle()
    if solution:
        for house in solution:
            if house['drink'] == 'water':
                return house['nationality']
    return "Unknown"

def owns_zebra() -> str:
    solution = solve_zebra_puzzle()
    if solution:
        for house in solution:
            if house['pet'] == 'zebra':
                return house['nationality']
    return "Unknown"
