def is_palindrome(number):
    """Check if a number is a palindrome."""
    return str(number) == str(number)[::-1]

def largest(min_factor=0, max_factor=None):
    """Given a range of numbers, find the largest palindromes which
       are products of two numbers within that range.

    :param min_factor: int with a default value of 0
    :param max_factor: int
    :return: tuple of (palindrome, iterable).
             Iterable should contain both factors of the palindrome in an arbitrary order.
    """
    if max_factor is None:
        raise ValueError("max_factor cannot be None")

    if min_factor > max_factor:
        raise ValueError("min must be <= max")

    palindromes = []
    for i in range(max_factor, min_factor - 1, -1):
        for j in range(i, min_factor - 1, -1):
            product = i * j
            if is_palindrome(product):
                palindromes.append((product, (i, j)))

    if not palindromes:
        return None, []

    return max(palindromes)

def smallest(min_factor=0, max_factor=None):
    """Given a range of numbers, find the smallest palindromes which
    are products of two numbers within that range.

    :param min_factor: int with a default value of 0
    :param max_factor: int
    :return: tuple of (palindrome, iterable).
    Iterable should contain both factors of the palindrome in an arbitrary order.
    """
    if max_factor is None:
        raise ValueError("max_factor cannot be None")

    if min_factor > max_factor:
        raise ValueError("min must be <= max")

    palindromes = []
    for i in range(min_factor, max_factor + 1):
        for j in range(i, max_factor + 1):
            product = i * j
            if is_palindrome(product):
                palindromes.append((product, (i, j)))

    if not palindromes:
        return None, []

    return min(palindromes)
