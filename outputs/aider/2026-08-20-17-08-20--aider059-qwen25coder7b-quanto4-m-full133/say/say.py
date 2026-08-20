def say(number):
    if not (0 <= number <= 999_999_999_999):
        raise ValueError("input out of range")

    def below_thousand(num):
        units = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
        teens = ["ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
        tens = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]

        if num < 10:
            return units[num]
        elif num < 20:
            return teens[num - 10]
        else:
            return tens[num // 10] + ('-' + units[num % 10] if num % 10 != 0 else '')

    def thousand(num):
        if num == 0:
            return ""
        elif num < 1000:
            return below_thousand(num) + " thousand"
        else:
            return below_thousand(num // 1000) + " thousand " + thousand(num % 1000)

    def million(num):
        if num == 0:
            return ""
        elif num < 1000000:
            return thousand(num) + " million"
        else:
            return below_thousand(num // 1000000) + " million " + thousand(num % 1000000)

    def billion(num):
        if num == 0:
            return ""
        elif num < 1000000000:
            return million(num) + " billion"
        else:
            return below_thousand(num // 1000000000) + " billion " + million(num % 1000000000)

    def trillion(num):
        if num == 0:
            return ""
        elif num < 1000000000000:
            return billion(num) + " trillion"
        else:
            return below_thousand(num // 1000000000000) + " trillion " + billion(num % 1000000000000)

    return trillion(number).strip()
