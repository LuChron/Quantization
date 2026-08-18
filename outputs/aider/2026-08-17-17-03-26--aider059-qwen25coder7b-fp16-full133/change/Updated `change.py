def find_fewest_coins(coins, target):
    if target < 0:
        raise ValueError("Target cannot be negative")
    
    # Initialize a list to store the minimum number of coins for each amount up to the target
    min_coins = [float('inf')] * (target + 1)
    min_coins[0] = 0  # Base case: 0 coins are needed to make the amount 0

    # List to store the last coin used to reach each amount
    last_coin_used = [-1] * (target + 1)

    # Iterate over each coin
    for coin in coins:
        # Update the minimum number of coins for each amount from coin to target
        for amount in range(coin, target + 1):
            if min_coins[amount - coin] + 1 < min_coins[amount]:
                min_coins[amount] = min_coins[amount - coin] + 1
                last_coin_used[amount] = coin

    # If min_coins[target] is still infinity, it means the target cannot be formed with the given coins
    if min_coins[target] == float('inf'):
        raise ValueError("Cannot make target with given coins")

    # Reconstruct the list of coins used to form the target
    result = []
    while target > 0:
        coin = last_coin_used[target]
        result.append(coin)
        target -= coin

    return result
