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
        area_code = cleaned_number[1:4]
        exchange_code = cleaned_number[4:7]
        subscriber_number = cleaned_number[7:]
        
        # Validate area code and exchange code
        if area_code.startswith('0') or area_code.startswith('1'):
            raise ValueError("area code cannot start with zero")
        if exchange_code.startswith('0') or exchange_code.startswith('1'):
            raise ValueError("exchange code cannot start with zero")
        
        # Store the cleaned number
        self.number = cleaned_number
        
        # Add area_code property
        self._area_code = area_code
    
    @property
    def area_code(self):
        return self._area_code
    
    def pretty(self):
        return f"({self._area_code})-{self.exchange_code}-{self.subscriber_number}"
    
    @property
    def exchange_code(self):
        return self.number[4:7]
    
    @property
    def subscriber_number(self):
        return self.number[7:]
