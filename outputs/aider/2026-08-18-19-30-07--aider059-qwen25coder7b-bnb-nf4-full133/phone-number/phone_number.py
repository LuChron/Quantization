class PhoneNumber:
    def __init__(self, number):
        # Remove all non-digit characters
        cleaned_number = ''.join(filter(str.isdigit, number))
        
        # Validate the length of the cleaned number
        if len(cleaned_number) < 10:
            raise ValueError("must not be fewer than 10 digits")
        elif len(cleaned_number) > 11:
            raise ValueError("must not be greater than 11 digits")
        elif len(cleaned_number) == 11 and cleaned_number[0] != '1':
            raise ValueError("11 digits must start with 1")
        
        # Assign the cleaned number to an instance variable
        self.number = cleaned_number
    
    @property
    def area_code(self):
        return self.number[:3]
    
    def pretty(self):
        return f"({self.area_code})-{self.number[3:6]}-{self.number[6:]}"
