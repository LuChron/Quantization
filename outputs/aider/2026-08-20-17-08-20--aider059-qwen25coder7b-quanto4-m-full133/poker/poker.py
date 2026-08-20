from collections import Counter

def evaluate_card(card):
    rank_map = {
        '2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9,
        'T': 10, 'J': 11, 'Q': 12, 'K': 13, 'A': 14
    }
    if not card or card[:-1] not in rank_map:
        raise ValueError("Invalid card: {}".format(card))
    return rank_map[card[:-1]]

def classify_hand(hand):
    ranks = sorted(evaluate_card(card) for card in hand)
    suits = set(card[-1] for card in hand)
    
    if len(suits) == 1:
        if ranks == list(range(ranks[0], ranks[0] + 5)):
            return 'Straight Flush'
        elif ranks == [2, 3, 4, 5, 14]:
            return 'Royal Flush'
    
    if len(set(ranks)) == 2:
        counts = Counter(ranks)
        if 4 in counts.values():
            return 'Four of a Kind'
        else:
            return 'Full House'
    
    if len(suits) == 1:
        return 'Flush'
    
    if ranks == list(range(ranks[0], ranks[0] + 5)):
        return 'Straight'
    
    if len(set(ranks)) == 3:
        counts = Counter(ranks)
        if 3 in counts.values():
            return 'Three of a Kind'
        else:
            return 'Two Pair'
    
    if len(set(ranks)) == 4:
        return 'One Pair'
    
    return 'High Card'

def best_hands(hands):
    hand_values = [(classify_hand(hand), hand) for hand in hands]
    max_value = max(hand_values, key=lambda x: (x[0], ranks_to_value(x[1])))
    return [hand for value, hand in hand_values if value == max_value[0]]

def ranks_to_value(hand):
    ranks = sorted(evaluate_card(card) for card in hand)
    return ranks[-1] * 1000 + ranks[-2] * 100 + ranks[-3] * 10 + ranks[-4] + ranks[-5]

# Example usage:
# hands = ["5H 5C 6S 7D KD", "2C 3S 8S 8D TD", "5D 8C 9S JS JD"]
# print(best_hands(hands))
