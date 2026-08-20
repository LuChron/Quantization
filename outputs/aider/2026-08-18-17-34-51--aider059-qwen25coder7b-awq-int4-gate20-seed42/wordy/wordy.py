def answer(question):
    # Remove leading and trailing whitespace
    question = question.strip()
    
    # Check if the question starts with "What is"
    if not question.startswith("What is"):
        raise ValueError("syntax error")
    
    # Remove "What is" and split the remaining string into parts
    question_parts = question.replace("?", "").split()
    
    # Initialize the result with the first number
    if not question_parts[1].isdigit() and not question_parts[1][0] == '-':
        raise ValueError("syntax error")
    result = int(question_parts[1])
    
    # Process the operations
    i = 2
    while i < len(question_parts):
        operation = question_parts[i]
        next_number = question_parts[i + 1]
        
        if not next_number.isdigit() and not next_number[0] == '-':
            raise ValueError("syntax error")
        
        next_number = int(next_number)
        
        if operation == "plus":
            result += next_number
        elif operation == "minus":
            result -= next_number
        elif operation == "multiplied by":
            result *= next_number
        elif operation == "divided by":
            if next_number == 0:
                raise ValueError("division by zero")
            result //= next_number
        else:
            raise ValueError("unknown operation")
        
        i += 2
    
    return result
