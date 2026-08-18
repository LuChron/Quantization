def say(number):
    if not (0 <= number <= 999_999_999_999):
        raise ValueError("input out of range")

    def below_20(num):
        switcher = {
            0: 'zero', 1: 'one', 2: 'two', 3: 'three', 4: 'four',
            5: 'five', 6: 'six', 7: 'seven', 8: 'eight', 9: 'nine',
            10: 'ten', 11: 'eleven', 12: 'twelve', 13: 'thirteen',
            14: 'fourteen', 15: 'fifteen', 16: 'sixteen', 17: 'seventeen',
            18: 'eighteen', 19: 'nineteen'
        }
        return switcher.get(num, '')

    def below_100(num):
        if num < 20:
            return below_20(num)
        elif num < 100:
            tens = num // 10
            ones = num % 10
            if ones == 0:
                return below_20(tens * 10)
            else:
                return below_20(tens * 10) + '-' + below_20(ones)

    def below_1000(num):
        if num < 100:
            return below_100(num)
        elif num < 1000:
            hundreds = num // 100
            remainder = num % 100
            if remainder == 0:
                return below_20(hundreds) + ' hundred'
            else:
                return below_20(hundreds) + ' hundred ' + below_100(remainder)

    # Add more helper functions for larger numbers as needed

    return below_1000(number)
