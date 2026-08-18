def measure(bucket_one, bucket_two, goal, start_bucket):
    if goal > max(bucket_one, bucket_two):
        raise ValueError("Goal cannot be greater than the capacity of either bucket.")
    
    if start_bucket not in ['one', 'two']:
        raise ValueError("Start bucket must be either 'one' or 'two'.")
    
    # Initialize the buckets
    bucket1 = 0
    bucket2 = 0
    
    # Determine which bucket to start filling
    if start_bucket == 'one':
        bucket1 = bucket_one
    else:
        bucket2 = bucket_two
    
    actions = 0
    
    while True:
        actions += 1
        
        if start_bucket == 'one':
            if bucket1 == goal:
                break
            elif bucket2 == 0:
                bucket2 = bucket_two
            elif bucket1 + bucket2 <= bucket_one:
                bucket1 += bucket2
                bucket2 = 0
            else:
                bucket2 -= (bucket_one - bucket1)
                bucket1 = bucket_one
        else:
            if bucket2 == goal:
                break
            elif bucket1 == 0:
                bucket1 = bucket_one
            elif bucket2 + bucket1 <= bucket_two:
                bucket2 += bucket1
                bucket1 = 0
            else:
                bucket1 -= (bucket_two - bucket2)
                bucket2 = bucket_two
        
        # Check if we violate the rule of emptying the starting bucket when the other is full
        if (start_bucket == 'one' and bucket1 == 0 and bucket2 == bucket_two) or \
           (start_bucket == 'two' and bucket2 == 0 and bucket1 == bucket_one):
            raise ValueError("Cannot end up with the starting bucket empty and the other bucket full.")
    
    return actions, start_bucket, abs(goal - (bucket1 if start_bucket == 'one' else bucket2))
