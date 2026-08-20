from collections import Counter

RANKS = '23456789TJQKA'
VALUES = {'2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9, 'T': 10, 'J': 11, 'Q': 12, 'K': 13, 'A': 14}

def best_hands(hands):
    def hand_rank(hand):
        cards = sorted(hand.split())
        ranks = [VALUES[card[-1]] for card in cards]
        suits = [card[-2] for card in cards]
        
        # Check for flush
        is_flush = len(set(suits)) == 1
        
        # Check for straight
        is_straight = len(set(ranks)) == 5 and max(ranks) - min(ranks) == 4
        
        # Check for royal flush
        is_royal_flush = is_flush and is_straight and ranks == [10, 11, 12, 13, 14]
        
        # Count the frequency of each rank
        rank_counts = Counter(ranks)
        
        # Check for four of a kind
        if 4 in rank_counts.values():
            return (7, rank_counts.most_common(1)[0][0], ranks)
        
        # Check for full house
        if 3 in rank_counts.values() and 2 in rank_counts.values():
            return (6, rank_counts.most_common(2))
        
        # Check for flush
        if is_flush:
            return (5, ranks)
        
        # Check for straight
        if is_straight:
            return (4, ranks)
        
        # Check for three of a kind
        if 3 in rank_counts.values():
            return (3, rank_counts.most_common(1)[0][0], ranks)
        
        # Check for two pair
        if sum(value == 2 for value in rank_counts.values()) == 2:
            return (2, rank_counts.most_common(2))
        
        # Check for one pair
        if 2 in rank_counts.values():
            return (1, rank_counts.most_common(1)[0][0], ranks)
        
        # High card
        return (0, ranks)
    
    ranked_hands = [(hand_rank(hand), hand) for hand in hands]
    best_rank = max(ranked_hands)[0]
    return [hand for rank, hand in ranked_hands if rank == best_rank]

# Example usage:
# print(best_hands(["2H 3D 5S 7H TH", "3C 3D 3S 9H 9H"]))
