class Luhn:
    def __init__(self, card_num):
        self.card_num = card_num.replace(" ", "")  # Remove spaces
        if not self.card_num.isdigit():  # Ensure only digits are present
            raise ValueError("Invalid characters in card number")
        if len(self.card_num) < 2:  # Strings of length 1 or less are not valid
            raise ValueError("Card number must be at least 2 digits long")

    def valid(self):
        total_sum = 0
        num_digits = len(self.card_num)
        parity = num_digits % 2

        for i in range(num_digits):
            digit = int(self.card_num[i])
            if i % 2 == parity:
                doubled_digit = digit * 2
                if doubled_digit > 9:
                    doubled_digit -= 9
                total_sum += doubled_digit
            else:
                total_sum += digit

        return total_sum % 10 == 0
