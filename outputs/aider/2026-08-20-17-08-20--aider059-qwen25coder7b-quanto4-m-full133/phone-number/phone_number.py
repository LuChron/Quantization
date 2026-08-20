import re

class PhoneNumber:
    def __init__(self, number):
        # Remove all non-digit characters
        cleaned_number = re.sub(r'\D', '', number)
        
        # Raise exceptions based on validation rules
        if len(cleaned_number) < 10:
            raise ValueError("must not be fewer than 10 digits")
        elif len(cleaned_number) > 11:
            raise ValueError("must not be greater than 11 digits")
        elif len(cleaned_number) == 11 and cleaned_number[0] != '1':
            raise ValueError("11 digits must start with 1")
        elif int(cleaned_number[3]) == 0:
            raise ValueError("exchange code cannot start with zero")
        elif int(cleaned_number[3]) == 1:
            raise ValueError("exchange code cannot start with one")
        elif not cleaned_number.isdigit():
            raise ValueError("letters not permitted")
        
        self.number = cleaned_number
    
    @property
    def area_code(self):
        return self.number[:3]
    
    def pretty(self):
        return f"({self.number[:3]})-{self.number[3:6]}-{self.number[6:]}"
