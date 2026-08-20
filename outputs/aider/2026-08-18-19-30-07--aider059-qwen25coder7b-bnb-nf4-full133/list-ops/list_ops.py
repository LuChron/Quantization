def append(list1, list2):
    result = list1[:]
    for item in list2:
        result.append(item)
    return result


def concat(lists):
    result = []
    for lst in lists:
        for item in lst:
            result.append(item)
    return result


def filter(predicate, lst):
    result = []
    for item in lst:
        if predicate(item):
            result.append(item)
    return result


def length(lst):
    count = 0
    for _ in lst:
        count += 1
    return count


def map(function, lst):
    result = []
    for item in lst:
        result.append(function(item))
    return result


def foldl(function, lst, initial):
    accumulator = initial
    for item in lst:
        accumulator = function(accumulator, item)
    return accumulator


def foldr(function, lst, initial):
    accumulator = initial
    for item in reversed(lst):
        accumulator = function(item, accumulator)
    return accumulator


def reverse(lst):
    result = []
    for i in range(length(lst)):
        result.append(lst[length(lst) - 1 - i])
    return result
