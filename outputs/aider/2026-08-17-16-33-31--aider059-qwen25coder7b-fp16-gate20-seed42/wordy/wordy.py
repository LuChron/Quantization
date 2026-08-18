def answer(question):
    # Remove leading/trailing whitespace and check for valid question format
    question = question.strip()
    if not question.startswith("What is") or not question.endswith("?"):
        raise ValueError("syntax error")

    # Extract the main part of the question
    question = question[8:-1]

    # Split the question into tokens
    tokens = question.split()

    # Initialize the result with the first number
    if not tokens[0].isdigit() and not tokens[0][0] == '-':
        raise ValueError("syntax error")
    result = int(tokens[0])

    # Process the tokens
    i = 1
    while i < len(tokens):
        if tokens[i] not in ["plus", "minus", "multiplied", "divided"]:
            raise ValueError("unknown operation")
        
        operation = tokens[i]
        if i + 1 >= len(tokens) or not (tokens[i + 1].isdigit() or (tokens[i + 1][0] == '-' and tokens[i + 1][1:].isdigit())):
            raise ValueError("syntax error")
        
        next_number = int(tokens[i + 1])
        
        if operation == "plus":
            result += next_number
        elif operation == "minus":
            result -= next_number
        elif operation == "multiplied":
            result *= next_number
        elif operation == "divided":
            if next_number == 0:
                raise ValueError("division by zero")
            result //= next_number
        
        i += 2

    return result
