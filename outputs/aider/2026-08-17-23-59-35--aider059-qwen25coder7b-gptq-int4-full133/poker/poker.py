from collections import Counter

def evaluate_card(card):
    ranks = '23456789TJQKA'
    return ranks.index(card[:-1])

def classify_hand(hand):
    ranks = sorted(evaluate_card(card) for card in hand)
    suits = set(card[-1] for card in hand)
    
    # Check for straight flush
    if len(suits) == 1 and ranks == list(range(min(ranks), max(ranks) + 1)):
        return 'Straight Flush', ranks
    
    # Check for four of a kind
    rank_counts = Counter(ranks)
    if 4 in rank_counts.values():
        return 'Four of a Kind', [rank for rank, count in rank_counts.items() if count == 4]
    
    # Check for full house
    if 3 in rank_counts.values() and 2 in rank_counts.values():
        return 'Full House', [rank for rank, count in rank_counts.items() if count == 3] + [rank for rank, count in rank_counts.items() if count == 2]
    
    # Check for flush
    if len(suits) == 1:
        return 'Flush', ranks
    
    # Check for straight
    if ranks == list(range(min(ranks), max(ranks) + 1)) or (ranks == [0, 1, 2, 3, 12]):
        return 'Straight', ranks
    
    # Check for three of a kind
    if 3 in rank_counts.values():
        return 'Three of a Kind', [rank for rank, count in rank_counts.items() if count == 3]
    
    # Check for two pair
    if sum(count == 2 for count in rank_counts.values()) == 2:
        return 'Two Pair', [rank for rank, count in rank_counts.items() if count == 2]
    
    # Check for one pair
    if 2 in rank_counts.values():
        return 'One Pair', [rank for rank, count in rank_counts.items() if count == 2]
    
    # High card
    return 'High Card', ranks

def best_hands(hands):
    hand_values = [(classify_hand(hand), hand) for hand in hands]
    best_value = max(hand_values, key=lambda x: x[0])
    return [hand for value, hand in hand_values if value == best_value[0]]
