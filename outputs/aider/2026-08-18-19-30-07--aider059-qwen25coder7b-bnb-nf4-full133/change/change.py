def find_fewest_coins(coins, target):
    if target < 0:
        raise ValueError("Target value cannot be negative")
    
    # Initialize a list to store the minimum number of coins needed for each amount
    min_coins = [float('inf')] * (target + 1)
    min_coins[0] = 0
    
    # Initialize a list to store the coins used for each amount
    coins_used = [-1] * (target + 1)
    
    # Iterate over each amount from 1 to target
    for amount in range(1, target + 1):
        for coin in coins:
            if amount >= coin:
                if min_coins[amount - coin] + 1 < min_coins[amount]:
                    min_coins[amount] = min_coins[amount - coin] + 1
                    coins_used[amount] = coin
    
    # If min_coins[target] is still infinity, it means the target cannot be formed with the given coins
    if min_coins[target] == float('inf'):
        raise ValueError("Cannot form target with given coins")
    
    # Reconstruct the coins used to make the target amount
    result = []
    while target > 0:
        coin = coins_used[target]
        result.append(coin)
        target -= coin
    
    return result
