def square_of_sum(number):
    total = sum(range(1, number + 1))
    return total ** 2


def sum_of_squares(number):
    return sum(x ** 2 for x in range(1, number + 1))


def difference_of_squares(number):
    return square_of_sum(number) - sum_of_squares(number)
