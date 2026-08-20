def square_root(number):
    if number < 0:
        raise ValueError("Cannot compute the square root of a negative number.")
    
    if number == 0:
        return 0
    
    # Initial guess will be half of the number
    guess = number / 2.0
    tolerance = 1e-10  # Define a tolerance level for precision
    
    while True:
        next_guess = (guess + number / guess) / 2
        if abs(next_guess - guess) < tolerance:
            return next_guess
        guess = next_guess
