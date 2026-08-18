def find(search_list, value):
    if not search_list:
        raise ValueError("value not in array")

    low = 0
    high = len(search_list) - 1

    while low <= high:
        mid = (low + high) // 2
        guess = search_list[mid]

        if guess == value:
            return mid
        elif guess > value:
            high = mid - 1
        else:
            low = mid + 1

    raise ValueError("value not in array")
