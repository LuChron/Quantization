def find_fewest_coins(coins, target):
    if target < 0:
        raise ValueError("can't make target with given coins")
    
    # Initialize a list to store the minimum number of coins needed for each amount up to the target
    min_coins = [float('inf')] * (target + 1)
    min_coins[0] = []
    
    # Initialize a list to store the last coin used to reach each amount
    last_coin_used = [-1] * (target + 1)
    
    # Iterate over each coin
    for coin in coins:
        # Update the min_coins list for all amounts greater than or equal to the current coin
        for amount in range(coin, target + 1):
            if min_coins[amount - coin] + 1 < min_coins[amount]:
                min_coins[amount] = min_coins[amount - coin] + 1
                last_coin_used[amount] = coin
    
    # If min_coins[target] is still infinity, it means it's not possible to make the target with the given coins
    if min_coins[target] == float('inf'):
        raise ValueError("can't make target with given coins")
    
    # Reconstruct the list of coins used to make the target
    result = []
    while target > 0:
        coin = last_coin_used[target]
        result.append(coin)
        target -= coin
    
    return result
