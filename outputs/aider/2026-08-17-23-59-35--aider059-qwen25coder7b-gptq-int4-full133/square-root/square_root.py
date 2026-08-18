def square_root(number):
    if number < 0:
        raise ValueError("Cannot compute the square root of a negative number.")
    
    if number == 0:
        return 0
    
    # Initial guess
    guess = number / 2.0
    
    while True:
        # Improved guess
        better_guess = (guess + number / guess) / 2.0
        
        # Check if the guess has stabilized
        if abs(better_guess - guess) < 1e-10:
            break
        
        guess = better_guess
    
    return int(guess)
