def measure(bucket_one, bucket_two, goal, start_bucket):
    if goal > max(bucket_one, bucket_two):
        raise ValueError("Goal cannot be greater than the capacity of either bucket.")
    
    if goal % gcd(bucket_one, bucket_two) != 0:
        raise ValueError("Goal cannot be measured with the given bucket capacities.")
    
    if start_bucket not in ['one', 'two']:
        raise ValueError("Start bucket must be either 'one' or 'two'.")
    
    # Initialize the buckets
    if start_bucket == 'one':
        current = {'one': bucket_one, 'two': 0}
    else:
        current = {'one': 0, 'two': bucket_two}
    
    actions = 0
    
    while True:
        actions += 1
        
        if current['one'] == goal:
            return actions, 'one', current['two']
        
        if current['two'] == goal:
            return actions, 'two', current['one']
        
        if start_bucket == 'one':
            if current['one'] > 0:
                pour_amount = min(current['one'], bucket_two - current['two'])
                current['one'] -= pour_amount
                current['two'] += pour_amount
            elif current['two'] < bucket_two:
                current['two'] = bucket_two
            else:
                current['one'] = bucket_one
        else:
            if current['two'] > 0:
                pour_amount = min(current['two'], bucket_one - current['one'])
                current['two'] -= pour_amount
                current['one'] += pour_amount
            elif current['one'] < bucket_one:
                current['one'] = bucket_one
            else:
                current['two'] = bucket_two
    
    return actions, 'one', current['two']

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a
