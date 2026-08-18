def maximum_value(maximum_weight, items):
    n = len(items)
    
    # Create a 2D array to store the maximum value at each step
    dp = [[0 for _ in range(maximum_weight + 1)] for _ in range(n + 1)]
    
    # Fill the dp array
    for i in range(1, n + 1):
        weight = items[i - 1]['weight']
        value = items[i - 1]['value']
        for w in range(1, maximum_weight + 1):
            if weight <= w:
                dp[i][w] = max(dp[i - 1][w], dp[i - 1][w - weight] + value)
            else:
                dp[i][w] = dp[i - 1][w]
    
    # The answer is in dp[n][maximum_weight]
    return dp[n][maximum_weight]
