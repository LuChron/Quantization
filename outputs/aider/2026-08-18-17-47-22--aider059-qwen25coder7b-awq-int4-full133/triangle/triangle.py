def equilateral(sides):
    a, b, c = sides
    if not (a > 0 and b > 0 and c > 0) or not (a + b >= c and b + c >= a and a + c >= b):
        return False
    return a == b == c


def isosceles(sides):
    a, b, c = sides
    if not (a > 0 and b > 0 and c > 0) or not (a + b >= c and b + c >= a and a + c >= b):
        return False
    return a == b or b == c or a == c


def scalene(sides):
    a, b, c = sides
    if not (a > 0 and b > 0 and c > 0) or not (a + b >= c and b + c >= a and a + c >= b):
        return False
    return a != b and b != c and a != c
