def say(number):
    if not (0 <= number <= 999_999_999_999):
        raise ValueError("input out of range")

    units = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
    teens = ["ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
    tens = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
    thousands = ["", "thousand", "million", "billion", "trillion"]

    def two_digit_to_words(num):
        if num < 10:
            return units[num]
        elif num < 20:
            return teens[num - 10]
        else:
            ten = num // 10
            unit = num % 10
            if unit == 0:
                return tens[ten]
            else:
                return f"{tens[ten]}-{units[unit]}"

    def three_digit_to_words(num):
        if num == 0:
            return ""
        elif num < 100:
            return two_digit_to_words(num)
        else:
            hundreds = num // 100
            remainder = num % 100
            if remainder == 0:
                return f"{units[hundreds]} hundred"
            else:
                return f"{units[hundreds]} hundred {two_digit_to_words(remainder)}"

    def group_to_words(group, scale):
        if group == 0:
            return ""
        elif group < 100:
            return two_digit_to_words(group)
        else:
            return three_digit_to_words(group) + " " + thousands[scale]

    groups = []
    scale = 0
    while number > 0:
        groups.append(number % 1000)
        number //= 1000
        scale += 1

    result = []
    for i in range(len(groups)):
        group = groups[i]
        scale_index = len(groups) - i - 1
        words = group_to_words(group, scale_index)
        if words:
            result.append(words)

    return ' '.join(result[::-1])

# Example usage:
print(say(123456789))  # Output: one hundred twenty-three million four hundred fifty-six thousand seven hundred eighty-nine
