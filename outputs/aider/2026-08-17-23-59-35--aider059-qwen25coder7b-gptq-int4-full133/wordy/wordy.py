import re

def answer(question):
    # Remove leading/trailing whitespace and check for valid question format
    question = question.strip()
    if not question.startswith("What is") or not question.endswith("?"):
        raise ValueError("syntax error")

    # Extract the numbers and operations from the question
    parts = re.findall(r'-?\d+|\b(?:plus|minus|multiplied by|divided by)\b', question[8:-1])
    
    if len(parts) < 3 or len(parts) % 2 != 1:
        raise ValueError("syntax error")

    # Convert numbers to integers
    numbers = [int(part) for part in parts if part.isdigit()]
    
    # Convert operations to symbols
    operations = [part for part in parts if part in ('+', '-', '*', '//')]
    
    # Check for division by zero
    if any(op == '/' and num == 0 for op, num in zip(operations, numbers)):
        raise ValueError("division by zero")

    # Evaluate the expression using the Shunting Yard algorithm
    def apply_operator(operators, values):
        operator = operators.pop()
        right = values.pop()
        left = values.pop()
        if operator == '+':
            values.append(left + right)
        elif operator == '-':
            values.append(left - right)
        elif operator == '*':
            values.append(left * right)
        elif operator == '//':
            values.append(left // right)

    def greater_precedence(op1, op2):
        precedence = {'+': 1, '-': 1, '*': 2, '//': 2}
        return precedence[op1] > precedence[op2]

    operators = []
    values = []

    for token in parts:
        if token.isdigit():
            values.append(int(token))
        elif token in ('+', '-', '*', '//'):
            while (operators and operators[-1] != '(' and
                   greater_precedence(operators[-1], token)):
                apply_operator(operators, values)
            operators.append(token)
        elif token == '(':
            operators.append(token)
        elif token == ')':
            while operators[-1] != '(':
                apply_operator(operators, values)
            operators.pop()

    while operators:
        apply_operator(operators, values)

    return values[0]
