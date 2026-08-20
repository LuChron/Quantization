def maximum_value(maximum_weight, items):
    n = len(items)
    
    # Create a 2D array to store results of subproblems
    dp = [[0 for w in range(maximum_weight + 1)] for i in range(n + 1)]
    
    # Build the dp array from bottom up
    for i in range(1, n + 1):
        for w in range(1, maximum_weight + 1):
            if items[i - 1]['weight'] <= w:
                dp[i][w] = max(dp[i - 1][w], dp[i - 1][w - items[i - 1]['weight']] + items[i - 1]['value'])
            else:
                dp[i][w] = dp[i - 1][w]
    
    # The maximum value is in the last cell of the dp array
    return dp[n][maximum_weight]
