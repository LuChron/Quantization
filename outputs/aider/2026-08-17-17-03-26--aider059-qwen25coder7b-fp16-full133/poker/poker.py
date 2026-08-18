from collections import Counter

RANKS = '23456789TJQKA'
VALUES = {
    '2': 2, 
    '3': 3, 
    '4': 4, 
    '5': 5, 
    '6': 6, 
    '7': 7, 
    '8': 8, 
    '9': 9, 
    'T': 10, 
    'J': 11, 
    'Q': 12, 
    'K': 13, 
    'A': 14,
    'S': 0,  # Adding suits to avoid KeyError
    'D': 0,
    'H': 0,
    'C': 0
}

def hand_value(hand):
    ranks = sorted([VALUES[card[0]] for card in hand], reverse=True)
    suits = set(card[1] for card in hand)
    
    # Check for straight flush
    if len(suits) == 1 and ranks == list(range(ranks[0], ranks[-1], -1)):
        return 8, ranks
    
    # Check for four of a kind
    rank_counts = Counter(ranks)
    if 4 in rank_counts.values():
        four_rank = [rank for rank, count in rank_counts.items() if count == 4][0]
        kicker = [rank for rank in ranks if rank != four_rank][0]
        return 7, (four_rank, kicker)
    
    # Check for full house
    if 3 in rank_counts.values() and 2 in rank_counts.values():
        three_rank = [rank for rank, count in rank_counts.items() if count == 3][0]
        two_rank = [rank for rank, count in rank_counts.items() if count == 2][0]
        return 6, (three_rank, two_rank)
    
    # Check for flush
    if len(suits) == 1:
        return 5, ranks
    
    # Check for straight
    if ranks == list(range(ranks[0], ranks[-1], -1)):
        return 4, ranks
    
    # Check for three of a kind
    if 3 in rank_counts.values():
        three_rank = [rank for rank, count in rank_counts.items() if count == 3][0]
        kickers = [rank for rank, count in rank_counts.items() if count == 1][:2]
        return 3, (three_rank, kickers)
    
    # Check for two pair
    if sum(1 for count in rank_counts.values() if count == 2) == 2:
        pairs = sorted([rank for rank, count in rank_counts.items() if count == 2], reverse=True)
        kicker = [rank for rank, count in rank_counts.items() if count == 1][0]
        return 2, (pairs, kicker)
    
    # Check for one pair
    if 2 in rank_counts.values():
        pair_rank = [rank for rank, count in rank_counts.items() if count == 2][0]
        kickers = [rank for rank, count in rank_counts.items() if count == 1][:3]
        return 1, (pair_rank, kickers)
    
    # High card
    return 0, ranks

def best_hands(hands):
    evaluated_hands = [(hand_value(hand), hand) for hand in hands]
    best_hand_value, best_hand = max(evaluated_hands)
    return [hand for hand_value, hand in evaluated_hands if hand_value == best_hand_value]
