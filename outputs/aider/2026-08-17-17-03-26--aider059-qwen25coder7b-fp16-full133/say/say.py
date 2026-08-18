def say(number):
    if not (0 <= number <= 99):
        raise ValueError("input out of range")

    units = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
    teens = ["ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
    tens = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]

    if number < 10:
        return units[number]
    elif number < 20:
        return teens[number - 10]
    else:
        ten, unit = divmod(number, 10)
        return f"{tens[ten]}-{units[unit]}" if unit != 0 else tens[ten]

# Uncomment the following lines to run the example usage
# if __name__ == '__main__':
#     print(say(22))  # Output: 'twenty-two'
#     print(say(14))  # Output: 'fourteen'
#     print(say(50))  # Output: 'fifty'
#     print(say(98))  # Output: 'ninety-eight'
#     print(say(-1))  # Raises ValueError: input out of range
#     print(say(100))  # Raises ValueError: input out of range
