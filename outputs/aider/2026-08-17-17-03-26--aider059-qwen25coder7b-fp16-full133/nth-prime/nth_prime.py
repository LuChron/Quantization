def prime(number):
    if number < 1:
        raise ValueError('there is no zeroth prime')

    def is_prime(num):
        if num <= 1:
            return False
        if num <= 3:
            return True
        if num % 2 == 0 or num % 3 == 0:
            return False
        i = 5
        while i * i <= num:
            if num % i == 0 or num % (i + 2) == 0:
                return False
            i += 6
        return True

    count = 0
    candidate = 2
    while True:
        if is_prime(candidate):
            count += 1
            if count == number:
                return candidate
        candidate += 1
