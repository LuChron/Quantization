def find_fewest_coins(coins, target):
    if target < 0:
        raise ValueError("Target cannot be negative")
    
    # Initialize a list to store the minimum number of coins for each amount up to the target
    min_coins = [float('inf')] * (target + 1)
    min_coins[0] = 0  # Base case: 0 coins are needed to make amount 0
    
    # List to store the coins used to achieve each amount
    coin_used = [-1] * (target + 1)
    
    # Iterate over each amount from 1 to target
    for amount in range(1, target + 1):
        for coin in coins:
            if amount >= coin:
                if min_coins[amount - coin] + 1 < min_coins[amount]:
                    min_coins[amount] = min_coins[amount - coin] + 1
                    coin_used[amount] = coin
    
    # If min_coins[target] is still infinity, it means the target cannot be formed with the given coins
    if min_coins[target] == float('inf'):
        raise ValueError("can't make target with given coins")
    
    # Reconstruct the list of coins used to form the target
    result = []
    while target > 0:
        coin = coin_used[target]
        result.append(coin)
        target -= coin
    
    return result
