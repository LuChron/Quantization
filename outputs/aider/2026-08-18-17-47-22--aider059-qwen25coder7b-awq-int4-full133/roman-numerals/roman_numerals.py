def roman(number):
    # Define the mapping of integer values to Roman numeral symbols
    val = [
        1000, 900, 500, 400,
        100, 90, 50, 40,
        10, 9, 5, 4,
        1
    ]
    syms = [
        "M", "CM", "D", "CD",
        "C", "XC", "L", "XL",
        "X", "IX", "V", "IV",
        "I"
    ]

    result = []
    i = 0
    while number > 0:
        for _ in range(number // val[i]):
            result.append(syms[i])
            number -= val[i]
        i += 1

    return ''.join(result)
