class Luhn:
    def __init__(self, card_num):
        self.card_num = card_num.replace(" ", "")  # Remove spaces
        if not self.card_num.isdigit() or len(self.card_num) <= 1:
            raise ValueError("Invalid card number")

    def valid(self):
        total_sum = 0
        num_digits = len(self.card_num)
        parity = num_digits % 2

        for i in range(num_digits):
            digit = int(self.card_num[i])
            if i % 2 == parity:
                digit *= 2
                if digit > 9:
                    digit -= 9
            total_sum += digit

        return total_sum % 10 == 0
