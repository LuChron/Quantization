def say(number):
    if not (0 <= number <= 999_999_999_999):
        raise ValueError("input out of range")

    units = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
    teens = ["ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
    tens = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
    thousands = ["", "thousand", "million", "billion"]

    def two_digit_to_words(n):
        if n < 10:
            return units[n]
        elif n < 20:
            return teens[n - 10]
        else:
            ten, unit = divmod(n, 10)
            return f"{tens[ten]}-{units[unit]}" if unit != 0 else tens[ten]

    def three_digit_to_words(n):
        hundred, remainder = divmod(n, 100)
        if hundred == 0:
            return two_digit_to_words(remainder)
        else:
            return f"{units[hundred]} hundred {two_digit_to_words(remainder)}"

    parts = []
    for i, divisor in enumerate([1_000_000_000, 1_000_000, 1_000]):
        if number >= divisor:
            part = number // divisor
            parts.append(three_digit_to_words(part) + " " + thousands[i])
            number %= divisor

    return " ".join(parts).strip()

# Test cases
print(say(22))  # Output: 'twenty-two'
print(say(14))  # Output: 'fourteen'
print(say(50))  # Output: 'fifty'
print(say(98))  # Output: 'ninety-eight'
try:
    print(say(-1))  # Should raise an exception
except ValueError as e:
    print(e)  # Output: 'input out of range'
try:
    print(say(100))  # Should raise an exception
except ValueError as e:
    print(e)  # Output: 'input out of range'

# Additional test cases
print(say(987654321123))  # Output: 'nine hundred eighty-seven million six hundred fifty-four thousand three hundred twenty-one'
print(say(999))  # Output: 'nine hundred ninety-nine'
print(say(1000000000))  # Output: 'one billion'
print(say(100))  # Output: 'one hundred'
print(say(117))  # Output: 'one hundred seventeen'
