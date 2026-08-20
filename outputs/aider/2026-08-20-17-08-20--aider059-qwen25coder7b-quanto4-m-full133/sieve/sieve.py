def primes(limit):
    if limit < 2:
        return []

    # Initialize a list to track whether each number is prime
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False  # 0 and 1 are not prime numbers

    p = 2
    while p * p <= limit:
        if is_prime[p]:
            for i in range(p * p, limit + 1, p):
                is_prime[i] = False
        p += 1

    # Collect all prime numbers
    prime_numbers = [p for p, prime in enumerate(is_prime) if prime]
    return prime_numbers
