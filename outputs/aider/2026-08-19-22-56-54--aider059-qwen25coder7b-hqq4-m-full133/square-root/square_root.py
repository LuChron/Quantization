def square_root(number):
    if number < 0:
        raise ValueError("Cannot compute the square root of a negative number.")
    
    if number == 0 or number == 1:
        return number
    
    # Initial guess will be half of the number
    guess = number / 2.0
    tolerance = 1e-10  # Tolerance level to determine when to stop iterating
    
    while True:
        next_guess = (guess + number / guess) / 2
        if abs(next_guess - guess) < tolerance:
            break
        guess = next_guess
    
    return int(guess)
