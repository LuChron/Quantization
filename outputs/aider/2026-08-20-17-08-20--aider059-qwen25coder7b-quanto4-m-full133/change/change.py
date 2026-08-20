def find_fewest_coins(coins, target):
    # Check for edge cases
    if target < 0:
        raise ValueError("target can't be negative")
    if target == 0:
        return []  # Return an empty list if the target is zero
    if not coins or min(coins) > target:
        raise ValueError("can't make target with given coins")

    # Initialize a list to store the minimum number of coins for each amount up to the target
    dp = [float('inf')] * (target + 1)
    dp[0] = 0  # Base case: 0 coins are needed to make the amount 0

    # Fill the dp array
    for coin in coins:
        for x in range(coin, target + 1):
            dp[x] = min(dp[x], dp[x - coin] + 1)

    # If dp[target] is still infinity, it means it's not possible to make the target with the given coins
    if dp[target] == float('inf'):
        raise ValueError("can't make target with given coins")

    # Extract the coins used to make the target
    result = []
    while target > 0:
        for coin in coins:
            if dp[target] == dp[target - coin] + 1:
                result.append(coin)
                target -= coin
                break

    return result
