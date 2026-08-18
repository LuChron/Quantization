def measure(bucket_one, bucket_two, goal, start_bucket):
    if goal > max(bucket_one, bucket_two):
        raise ValueError("Goal cannot be greater than the capacity of the larger bucket.")
    
    if start_bucket not in ['one', 'two']:
        raise ValueError("Start bucket must be either 'one' or 'two'.")
    
    # Initialize the buckets
    if start_bucket == 'one':
        bucket1 = bucket_one
        bucket2 = 0
    else:
        bucket1 = 0
        bucket2 = bucket_two
    
    actions = 0
    
    while True:
        actions += 1
        
        if bucket1 == goal:
            return actions, 'one', bucket2
        elif bucket2 == goal:
            return actions, 'two', bucket1
        
        if start_bucket == 'one':
            if bucket2 < bucket_two:
                transfer = min(bucket_one - bucket1, bucket_two - bucket2)
                bucket1 -= transfer
                bucket2 += transfer
            elif bucket1 > 0:
                bucket1 = 0
            else:
                start_bucket = 'two'
        else:
            if bucket1 < bucket_one:
                transfer = min(bucket_two - bucket2, bucket_one - bucket1)
                bucket2 -= transfer
                bucket1 += transfer
            elif bucket2 > 0:
                bucket2 = 0
            else:
                start_bucket = 'one'

# Example usage:
# result = measure(7, 11, 6, 'one')
# print(result)  # Output: (6, 'one', 5)
