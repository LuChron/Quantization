def answer(question):
    # Remove leading/trailing whitespace and check for valid question format
    question = question.strip()
    if not question.startswith("What is") or not question.endswith("?"):
        raise ValueError("syntax error")

    # Extract the numbers and operations from the question
    parts = question[8:-1].replace('-', ' -').replace('+', ' +').split()
    if len(parts) % 2 != 1:
        raise ValueError("syntax error")

    result = int(parts[0])
    i = 1
    while i < len(parts):
        operation = parts[i]
        num = int(parts[i + 1])

        if operation == "plus":
            result += num
        elif operation == "minus":
            result -= num
        elif operation == "multiplied":
            if i + 2 >= len(parts) or parts[i + 2] != "by":
                raise ValueError("syntax error")
            result *= num
            i += 1  # Skip the next part since 'by' is already processed
        elif operation == "divided":
            if i + 2 >= len(parts) or parts[i + 2] != "by":
                raise ValueError("syntax error")
            if num == 0:
                raise ValueError("division by zero")
            result //= num
            i += 1  # Skip the next part since 'by' is already processed
        else:
            raise ValueError("unknown operation")

        i += 2

    return result
