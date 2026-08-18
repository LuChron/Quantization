def primes(limit):
    if limit < 2:
        return []

    # Initialize a list to track prime status of numbers
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False  # 0 and 1 are not prime numbers

    p = 2
    while p * p <= limit:
        if is_prime[p]:
            for i in range(p * p, limit + 1, p):
                is_prime[i] = False
        p += 1

    # Collect all prime numbers
    return [p for p in range(2, limit + 1) if is_prime[p]]
