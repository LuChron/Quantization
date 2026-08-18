def primes(limit):
    if limit < 2:
        return []

    # Create a boolean array "prime[0..limit]" and initialize
    # all entries it as true. A value in prime[i] will
    # finally be false if i is Not a prime, else true.
    prime = [True for _ in range(limit + 1)]
    p = 2
    while (p * p <= limit):
        
        # If prime[p] is not changed, then it is a prime
        if (prime[p] == True):
            
            # Updating all multiples of p to not prime
            for i in range(p * p, limit + 1, p):
                prime[i] = False
        p += 1
    
    # Collecting all prime numbers
    prime_numbers = []
    for p in range(2, limit + 1):
        if prime[p]:
            prime_numbers.append(p)
    
    return prime_numbers
