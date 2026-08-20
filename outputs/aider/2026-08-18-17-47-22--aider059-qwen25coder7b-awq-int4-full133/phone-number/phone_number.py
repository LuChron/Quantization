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
        
        # Extract area code and exchange code
        if len(cleaned_number) == 11:
            cleaned_number = cleaned_number[1:]
        
        area_code = cleaned_number[:3]
        exchange_code = cleaned_number[3:6]
        subscriber_number = cleaned_number[6:]
        
        # Validate area code
        if area_code[0] in ['0', '1']:
            raise ValueError("area code cannot start with zero or one")
        
        # Validate exchange code
        if exchange_code[0] in ['0', '1']:
            raise ValueError("exchange code cannot start with zero or one")
        
        # Store the cleaned number
        self.number = cleaned_number
        
        # Store the area code
        self.area_code = area_code
    
    def pretty(self):
        return f"({self.area_code})-{self.exchange_code}-{self.subscriber_number}"
