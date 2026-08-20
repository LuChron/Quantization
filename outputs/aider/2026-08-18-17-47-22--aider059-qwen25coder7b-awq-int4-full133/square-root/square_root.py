def square_root(number):
    if number < 0:
        raise ValueError("Cannot compute the square root of a negative number.")
    
    if number == 0:
        return 0
    
    # Initial guess will be half of the number
    guess = number / 2.0
    
    # Tolerance level for the approximation
    tolerance = 1e-10
    
    while True:
        # Babylonian method formula
        next_guess = (guess + number / guess) / 2.0
        
        # Check if the difference is within the tolerance level
        if abs(next_guess - guess) < tolerance:
            return int(next_guess)
        
        guess = next_guess
