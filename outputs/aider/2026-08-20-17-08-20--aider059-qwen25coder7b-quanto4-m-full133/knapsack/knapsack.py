def maximum_value(maximum_weight, items):
    n = len(items)
    
    # Create a 2D array dp with dimensions (n+1) x (maximum_weight + 1)
    dp = [[0 for _ in range(maximum_weight + 1)] for _ in range(n + 1)]
    
    # Fill the dp array
    for i in range(1, n + 1):
        for w in range(1, maximum_weight + 1):
            if items[i - 1]['weight'] <= w:
                dp[i][w] = max(dp[i - 1][w], dp[i - 1][w - items[i - 1]['weight']] + items[i - 1]['value'])
            else:
                dp[i][w] = dp[i - 1][w]
    
    # The maximum value is in the bottom-right cell of the dp array
    return dp[n][maximum_weight]
