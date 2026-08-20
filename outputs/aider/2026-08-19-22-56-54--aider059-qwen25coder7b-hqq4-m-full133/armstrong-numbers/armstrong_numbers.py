def is_armstrong_number(number):
    # Convert the number to a string to iterate over each digit
    digits = str(number)
    num_digits = len(digits)
    
    # Calculate the sum of each digit raised to the power of the number of digits
    sum_of_powers = sum(int(digit) ** num_digits for digit in digits)
    
    # Check if the sum is equal to the original number
    return sum_of_powers == number
