def square_of_sum(number):
    sum_natural_numbers = sum(range(1, number + 1))
    return sum_natural_numbers ** 2


def sum_of_squares(number):
    return sum(x ** 2 for x in range(1, number + 1))


def difference_of_squares(number):
    return square_of_sum(number) - sum_of_squares(number)
