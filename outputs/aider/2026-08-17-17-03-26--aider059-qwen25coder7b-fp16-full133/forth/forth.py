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

    i = 0

    while i < len(words):
        word = words[i]

        if word.isdigit():
            stack.append(int(word))
        elif word.isalpha() or any(char in "!@#$%^&*()-_=+[]{}|;:,.<>?/" for char in word):
            if word == '+':
                if len(stack) < 2:
                    raise StackUnderflowError("Not enough elements on the stack for addition")
                b = stack.pop()
                a = stack.pop()
                stack.append(a + b)
            elif word == '-':
                if len(stack) < 2:
                    raise StackUnderflowError("Not enough elements on the stack for subtraction")
                b = stack.pop()
                a = stack.pop()
                stack.append(a - b)
            elif word == '*':
                if len(stack) < 2:
                    raise StackUnderflowError("Not enough elements on the stack for multiplication")
                b = stack.pop()
                a = stack.pop()
                stack.append(a * b)
            elif word == '/':
                if len(stack) < 2:
                    raise StackUnderflowError("Not enough elements on the stack for division")
                b = stack.pop()
                a = stack.pop()
                if b == 0:
                    raise ZeroDivisionError("Divide by zero")
                stack.append(a // b)
            elif word == 'DUP':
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
                if len(stack) < 2:
                    raise StackUnderflowError("Not enough elements on the stack for OVER")
                stack.append(stack[-2])
            else:
                # Check if the word is a defined word
                if word.startswith(':') and word.endswith(';'):
                    definition = ' '.join(words[i+1:i+words[i:].index(';')])
                    define_word(word[1:-1], definition)
                    i += words[i:].index(';')
                else:
                    raise ValueError(f"Undefined operation: {word}")
        i += 1

    return stack


def define_word(word_name, definition):
    global words
    words[word_name] = definition.split()


# Example usage:
input_data = "3 4 + 2 *"
result = evaluate(input_data)
print(result)  # Output: [14]
