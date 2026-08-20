def prime(number):
    if number < 1:
        raise ValueError('there is no zeroth prime')

    count = 0
    num = 2
    while True:
        if all(num % i != 0 for i in range(2, int(num**0.5) + 1)):
            count += 1
            if count == number:
                return num
        num += 1
