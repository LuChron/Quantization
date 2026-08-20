class StackUnderflowError(Exception):
    """Exception raised when Stack is not full.
       message: explanation of the error.
    """
    def __init__(self, message):
        self.message = message


def evaluate(input_data):
    stack = []
    if isinstance(input_data, list):
        input_data = ' '.join(str(item).upper() for item in input_data)
    words = input_data.split()
    i = 0

    while i < len(words):
        word = words[i]

        if word.isdigit():
            stack.append(int(word))
        elif word.isalpha():
            if word.startswith(':'):
                # Define a new word
                name = word[1:]
                definition = []
                i += 1
                while words[i] != ';':
                    definition.append(words[i])
                    i += 1
                define_word(stack, name, definition)
            else:
                # Execute an existing word
                execute_word(stack, word)
        else:
            raise ValueError(f"Undefined operation: {word}")

        i += 1

    return stack


def define_word(stack, name, definition):
    # Store the definition in the stack
    stack.append((name, definition))


def execute_word(stack, word):
    if word == '+':
        b = stack.pop()
        a = stack.pop()
        stack.append(a + b)
    elif word == '-':
        b = stack.pop()
        a = stack.pop()
        stack.append(a - b)
    elif word == '*':
        b = stack.pop()
        a = stack.pop()
        stack.append(a * b)
    elif word == '/':
        b = stack.pop()
        a = stack.pop()
        if b == 0:
            raise ZeroDivisionError("Divide by zero")
        stack.append(a // b)
    elif word == 'DUP':
        if len(stack) < 1:
            raise StackUnderflowError("Not enough items on stack for DUP")
        stack.append(stack[-1])
    elif word == 'DROP':
        if len(stack) < 1:
            raise StackUnderflowError("Not enough items on stack for DROP")
        stack.pop()
    elif word == 'SWAP':
        if len(stack) < 2:
            raise StackUnderflowError("Not enough items on stack for SWAP")
        stack[-1], stack[-2] = stack[-2], stack[-1]
    elif word == 'OVER':
        if len(stack) < 1:
            raise StackUnderflowError("Not enough items on stack for OVER")
        stack.append(stack[-1])
    else:
        raise ValueError(f"Undefined operation: {word}")
