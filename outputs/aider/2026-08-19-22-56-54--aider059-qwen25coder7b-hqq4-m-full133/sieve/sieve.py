def primes(limit):
    if limit < 2:
        return []

    # Initialize a list to track prime status of numbers
    is_prime = [True] * (limit + 1)
    p = 2

    while (p * p <= limit):
        if (is_prime[p] == True):
            # Update all multiples of p to not prime
            for i in range(p * p, limit + 1, p):
                is_prime[i] = False
        p += 1

    # Collect all prime numbers
    prime_numbers = []
    for p in range(2, limit + 1):
        if is_prime[p]:
            prime_numbers.append(p)

    return prime_numbers
