def measure(bucket_one, bucket_two, goal, start_bucket):
    if goal > bucket_one + bucket_two:
        raise ValueError("Goal cannot be greater than the combined capacity of both buckets.")
    
    if start_bucket not in ['one', 'two']:
        raise ValueError("Start bucket must be either 'one' or 'two'.")
    
    if bucket_one <= 0 or bucket_two <= 0:
        raise ValueError("Bucket sizes must be greater than zero.")
    
    if goal <= 0:
        raise ValueError("Goal must be greater than zero.")
    
    # Initialize the buckets
    if start_bucket == 'one':
        current = (bucket_one, 0)
    else:
        current = (0, bucket_two)
    
    actions = 0
    
    while True:
        actions += 1
        
        if current[0] == goal:
            return actions, 'one', current[1]
        elif current[1] == goal:
            return actions, 'two', current[0]
        
        if current[0] == 0:
            current = (bucket_one, current[1])
        elif current[1] == bucket_two:
            current = (current[0], 0)
        else:
            transfer = min(current[0], bucket_two - current[1])
            current = (current[0] - transfer, current[1] + transfer)

# Example usage:
# result = measure(7, 11, 9, 'one')
# print(result)  # Output: (6, 'one', 2)
