def find_fewest_coins(coins, target):
    if target < 0:
        raise ValueError("Target value cannot be negative")

    # Initialize a list to store the minimum number of coins needed for each amount
    min_coins = [float('inf')] * (target + 1)
    min_coins[0] = 0  # Base case: 0 coins are needed to make change for 0

    # Create a list to store the last coin used for each amount
    last_coin_used = [-1] * (target + 1)

    # Iterate over each coin
    for coin in coins:
        # Update the minimum number of coins needed for each amount
        for amount in range(coin, target + 1):
            if min_coins[amount - coin] + 1 < min_coins[amount]:
                min_coins[amount] = min_coins[amount - coin] + 1
                last_coin_used[amount] = coin

    # If min_coins[target] is still infinity, it means the target cannot be formed with the given coins
    if min_coins[target] == float('inf'):
        raise ValueError("Cannot make target with given coins")

    # Reconstruct the list of coins used
    result = []
    while target > 0:
        coin = last_coin_used[target]
        result.insert(0, coin)  # Insert at the beginning to maintain the correct order
        target -= coin

    return result
