def answer(question):
    # Remove leading/trailing whitespace and check for valid question format
    question = question.strip()
    if not question.startswith("What is") or not question.endswith("?"):
        raise ValueError("syntax error")

    # Extract the numbers and operations from the question
    question = question[8:-1]  # Remove "What is" and "?"
    tokens = []
    buffer = ""
    for char in question:
        if char.isdigit():
            buffer += char
        elif char.isalpha():
            if buffer:
                tokens.append(int(buffer))
                buffer = ""
            tokens.append(char)
        elif char == " ":
            if buffer:
                tokens.append(int(buffer))
                buffer = ""
    if buffer:
        tokens.append(int(buffer))

    if len(tokens) % 2 != 1:
        raise ValueError("syntax error")

    result = tokens[0]
    i = 1
    while i < len(tokens):
        operation = tokens[i]
        next_number = tokens[i + 1]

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
        else:
            raise ValueError("unknown operation")

        i += 2

    return result
