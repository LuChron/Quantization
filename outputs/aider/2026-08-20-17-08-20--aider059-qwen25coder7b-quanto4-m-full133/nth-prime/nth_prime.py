def prime(number):
    if number < 1:
        raise ValueError('there is no zeroth prime')

    count = 0
    candidate = 2
    while True:
        if all(candidate % i != 0 for i in range(2, int(candidate**0.5) + 1)):
            count += 1
            if count == number:
                return candidate
        candidate += 1
