def measure(bucket_one, bucket_two, goal, start_bucket):
    if goal > max(bucket_one, bucket_two):
        raise ValueError("Goal cannot be greater than the capacity of either bucket.")
    
    if start_bucket not in ['one', 'two']:
        raise ValueError("Start bucket must be either 'one' or 'two'.")
    
    # Initialize the buckets
    if start_bucket == 'one':
        bucket_a = bucket_one
        bucket_b = 0
    else:
        bucket_a = 0
        bucket_b = bucket_two
    
    actions = 0
    
    while True:
        actions += 1
        
        if bucket_a == goal:
            return actions, 'one', bucket_b
        elif bucket_b == goal:
            return actions, 'two', bucket_a
        
        if bucket_a == 0:
            bucket_a = bucket_one
        elif bucket_b == bucket_two:
            bucket_b = 0
        else:
            transfer = min(bucket_a, bucket_two - bucket_b)
            bucket_a -= transfer
            bucket_b += transfer
    
    return actions, 'one', bucket_b
