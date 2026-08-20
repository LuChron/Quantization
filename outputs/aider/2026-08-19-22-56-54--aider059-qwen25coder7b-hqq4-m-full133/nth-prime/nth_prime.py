def prime(number):
    if number < 1:
        raise ValueError('there is no zeroth prime')

    def is_prime(num):
        if num <= 1:
            return False
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                return False
        return True

    count = 0
    candidate = 2
    while True:
        if is_prime(candidate):
            count += 1
            if count == number:
                return candidate
        candidate += 1
