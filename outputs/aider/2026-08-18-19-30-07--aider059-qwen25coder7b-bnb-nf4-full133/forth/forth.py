class StackUnderflowError(Exception):
    """Exception raised when Stack is not full.
       message: explanation of the error.
    """
    def __init__(self, message):
        self.message = message


def evaluate(input_data):
    stack = []
    words = input_data if isinstance(input_data, list) else input_data.split()
    definitions = {}

    i = 0
    while i < len(words):
        word = words[i].lower()

        if word.isdigit():
            stack.append(int(word))
        elif word.isalpha() and word not in ['+', '-', '*', '/', 'dup', 'drop', 'swap', 'over']:
            if word in definitions:
                stack.extend(evaluate(' '.join(definitions[word])))
            else:
                raise ValueError(f"Undefined word: {word}")
        elif word == '+':
            if len(stack) < 2:
                raise StackUnderflowError("Insufficient number of items in stack")
            b = stack.pop()
            a = stack.pop()
            stack.append(a + b)
        elif word == '-':
            if len(stack) < 2:
                raise StackUnderflowError("Insufficient number of items in stack")
            b = stack.pop()
            a = stack.pop()
            stack.append(a - b)
        elif word == '*':
            if len(stack) < 2:
                raise StackUnderflowError("Insufficient number of items in stack")
            b = stack.pop()
            a = stack.pop()
            stack.append(a * b)
        elif word == '/':
            if len(stack) < 2:
                raise StackUnderflowError("Insufficient number of items in stack")
            b = stack.pop()
            a = stack.pop()
            if b == 0:
                raise ZeroDivisionError("divide by zero")
            stack.append(a // b)
        elif word == 'dup':
            if len(stack) < 1:
                raise StackUnderflowError("Insufficient number of items in stack")
            stack.append(stack[-1])
        elif word == 'drop':
            if len(stack) < 1:
                raise StackUnderflowError("Insufficient number of items in stack")
            stack.pop()
        elif word == 'swap':
            if len(stack) < 2:
                raise StackUnderflowError("Insufficient number of items in stack")
            stack[-1], stack[-2] = stack[-2], stack[-1]
        elif word == 'over':
            if len(stack) < 2:
                raise StackUnderflowError("Insufficient number of items in stack")
            stack.append(stack[-2])
        elif word == ':':
            if i + 2 >= len(words) or words[i + 2] != ';':
                raise ValueError("Invalid definition syntax")
            word_name = words[i + 1].lower()
            if word_name in definitions:
                raise ValueError(f"Redeclaration of word: {word_name}")
            definition_start = i + 3
            definition_end = words.index(';', definition_start)
            definitions[word_name] = words[definition_start:definition_end]
            i = definition_end
        elif word == ';':
            raise ValueError("Unexpected end of definition")
        else:
            raise ValueError(f"Unknown word: {word}")

        i += 1

    return stack
