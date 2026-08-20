from collections import Counter

def best_hands(hands):
    def evaluate_hand(hand):
        ranks = '23456789TJQKA'
        rank_values = {rank: i for i, rank in enumerate(ranks)}
        suits = [card[1] for card in hand]
        values = [rank_values.get(card[:2], rank_values[card[0]]) for card in hand]
        
        # Check for straight flush
        if len(set(suits)) == 1 and all(values[i+1] - values[i] == 1 for i in range(4)):
            return (8, max(values))
        
        # Check for four of a kind
        counts = Counter(values)
        if 4 in counts.values():
            return (7, max(counts.keys()), min(counts.keys()))
        
        # Check for full house
        if 3 in counts.values() and 2 in counts.values():
            return (6, max(counts.keys()), min(counts.keys()))
        
        # Check for flush
        if len(set(suits)) == 1:
            return (5, sorted(values, reverse=True))
        
        # Check for straight
        if all(values[i+1] - values[i] == 1 for i in range(4)):
            return (4, max(values))
        
        # Check for three of a kind
        if 3 in counts.values():
            return (3, max(counts.keys()), min(counts.keys()))
        
        # Check for two pair
        pairs = [key for key, val in counts.items() if val == 2]
        if len(pairs) == 2:
            return (2, max(pairs), min(pairs))
        
        # Check for one pair
        if 2 in counts.values():
            return (1, max(counts.keys()), min(counts.keys()))
        
        # High card
        return (0, sorted(values, reverse=True))
    
    evaluated_hands = [(evaluate_hand(hand), hand) for hand in hands]
    best_value = max(evaluated_hands)[0]
    best_hands = [hand for value, hand in evaluated_hands if value == best_value]
    
    return best_hands
