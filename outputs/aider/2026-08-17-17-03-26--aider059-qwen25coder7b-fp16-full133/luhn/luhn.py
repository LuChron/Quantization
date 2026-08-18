class Luhn:
    def __init__(self, card_num):
        self.card_num = card_num.replace(" ", "")

    def valid(self):
        if len(self.card_num) <= 1 or not self.card_num.isdigit():
            return False
        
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
