from math import gcd

def measure(bucket_one, bucket_two, goal, start_bucket):
    if goal > max(bucket_one, bucket_two):
        raise ValueError("Goal cannot be greater than the largest bucket capacity.")
    
    if goal % gcd(bucket_one, bucket_two) != 0:
        raise ValueError("Goal cannot be measured with the given bucket sizes.")
    
    if start_bucket not in ['one', 'two']:
        raise ValueError("Start bucket must be either 'one' or 'two'.")
    
    # Initialize buckets
    if start_bucket == 'one':
        current = (bucket_one, 0)
    else:
        current = (0, bucket_two)
    
    target_bucket_index = 0 if start_bucket == 'one' else 1
    other_bucket_index = 1 if start_bucket == 'one' else 0
    
    actions = 0
    
    while current[target_bucket_index] != goal:
        if current[target_bucket_index] + current[other_bucket_index] <= bucket_two:
            # Pour from target to other
            transfer = min(current[target_bucket_index], bucket_two - current[other_bucket_index])
            current[target_bucket_index] -= transfer
            current[other_bucket_index] += transfer
        elif current[other_bucket_index] > 0:
            # Pour from other to target
            transfer = min(current[other_bucket_index], bucket_one - current[target_bucket_index])
            current[other_bucket_index] -= transfer
            current[target_bucket_index] += transfer
        else:
            # Fill the other bucket
            current[other_bucket_index] = bucket_two
        
        actions += 1
    
    return actions, ('one', 'two')[target_bucket_index], current[other_bucket_index]
