def square_root(number):
    if number < 0:
        raise ValueError("Cannot compute the square root of a negative number.")
    
    if number == 0:
        return 0
    
    # Initial guess will be half of the number
    guess = number / 2.0
    
    while True:
        # Calculate the next guess using the Babylonian method
        better_guess = (guess + number / guess) / 2.0
        
        # Check if the guess has stabilized (within a small tolerance)
        if abs(guess - better_guess) < 1e-10:
            return int(better_guess)
        
        guess = better_guess
