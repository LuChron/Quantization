from typing import List, Tuple

def best_hands(hands: List[str]) -> List[str]:
    def card_value(card: str) -> int:
        rank = card[:-1]
        if rank.isdigit():
            return int(rank)
        elif rank == 'T':
            return 10
        elif rank == 'J':
            return 11
        elif rank == 'Q':
            return 12
        elif rank == 'K':
            return 13
        elif rank == 'A':
            return 14
        else:
            raise ValueError(f"Invalid card rank: {rank}")
    
    def hand_rank(hand: str) -> Tuple[int, List[int]]:
        ranks = sorted([card_value(card) for card in hand.split()], reverse=True)
        suits = set(card[-1] for card in hand.split())
        
        # Check for straight flush
        if len(suits) == 1 and ranks == list(range(max(ranks), max(ranks) - 5, -1)):
            return (8, ranks)
        
        # Check for four of a kind
        counts = [ranks.count(rank) for rank in set(ranks)]
        if 4 in counts:
            return (7, ranks)
        
        # Check for full house
        if 2 in counts and 3 in counts:
            return (6, ranks)
        
        # Check for flush
        if len(suits) == 1:
            return (5, ranks)
        
        # Check for straight
        if ranks == list(range(max(ranks), max(ranks) - 5, -1)):
            return (4, ranks)
        
        # Check for three of a kind
        if 3 in counts:
            return (3, ranks)
        
        # Check for two pair
        if counts.count(2) == 2:
            return (2, ranks)
        
        # Check for one pair
        if 2 in counts:
            return (1, ranks)
        
        # High card
        return (0, ranks)
    
    # Get the highest rank among all hands
    highest_rank = max(hand_rank(hand)[0] for hand in hands)
    
    # Filter out hands that do not have the highest rank
    best_hands = [hand for hand, rank in [(hand, hand_rank(hand)) for hand in hands] if rank[0] == highest_rank]
    
    return best_hands

# Example usage:
# hands = ["5H 5C 6S 7S KD", "2C 3S 8S 8D TD", "5D 8C 9S JS JD"]
# print(best_hands(hands))
