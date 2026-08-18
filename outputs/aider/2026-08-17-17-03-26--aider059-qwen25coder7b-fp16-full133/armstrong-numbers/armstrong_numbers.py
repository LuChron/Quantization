def is_armstrong_number(number):
    # Convert the number to a string to get the digits
    digits = str(number)
    
    # Calculate the number of digits
    num_digits = len(digits)
    
    # Calculate the sum of each digit raised to the power of the number of digits
    sum_of_powers = sum(int(digit) ** num_digits for digit in digits)
    
    # Check if the sum of powers is equal to the original number
    return sum_of_powers == number
