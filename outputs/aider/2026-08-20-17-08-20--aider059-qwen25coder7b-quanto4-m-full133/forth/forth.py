class StackUnderflowError(Exception):
    """Exception raised when Stack is not full.
       message: explanation of the error.
    """
    def __init__(self, message):
        self.message = message


def evaluate(input_data):
    stack = []
    if isinstance(input_data, str):
        words = input_data.upper().split()
    else:
        words = input_data

    words_dict = {}  # Define words_dict here

    for word in words:
        if word.isdigit():
            stack.append(int(word))
        elif word in "+-*/":
            if len(stack) < 2:
                raise StackUnderflowError("Not enough elements on the stack for operation")
            b = stack.pop()
            a = stack.pop()
            if word == '+':
                stack.append(a + b)
            elif word == '-':
                stack.append(a - b)
            elif word == '*':
                stack.append(a * b)
            elif word == '/':
                if b == 0:
                    raise ZeroDivisionError("Divide by zero")
                stack.append(a // b)
        elif word in "DUP DROP SWAP OVER".split():
            if word == 'DUP':
                if len(stack) < 1:
                    raise StackUnderflowError("Not enough elements on the stack for DUP")
                stack.append(stack[-1])
            elif word == 'DROP':
                if len(stack) < 1:
                    raise StackUnderflowError("Not enough elements on the stack for DROP")
                stack.pop()
            elif word == 'SWAP':
                if len(stack) < 2:
                    raise StackUnderflowError("Not enough elements on the stack for SWAP")
                stack[-1], stack[-2] = stack[-2], stack[-1]
            elif word == 'OVER':
                if len(stack) < 1:
                    raise StackUnderflowError("Not enough elements on the stack for OVER")
                stack.append(stack[-1])
        elif word.startswith(':') and word.endswith(';'):
            # Define a new word
            parts = word[1:-1].strip().split(' ')
            if len(parts) < 3:
                raise ValueError("Invalid definition")
            name = parts[0]
            definition = parts[1:]
            words_dict[name] = definition
        else:
            if word in words_dict:
                # Replace the word with its definition
                words_dict[word] = words_dict[word]
                for sub_word in words_dict[word]:
                    evaluate(sub_word)
            else:
                raise ValueError(f"Undefined operation: {word}")

    return stack
