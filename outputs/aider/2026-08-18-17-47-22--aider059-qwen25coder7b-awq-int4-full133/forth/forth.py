class StackUnderflowError(Exception):
    """Exception raised when Stack is not full.
       message: explanation of the error.
    """
    def __init__(self, message):
        self.message = message


def evaluate(input_data):
    stack = []
    words = input_data.upper().split() if isinstance(input_data, str) else input_data
    
    i = 0
    while i < len(words):
        word = words[i]
        
        if word.isdigit():
            stack.append(int(word))
        elif word.isalpha() and word.islower():
            if word in stack:
                index = stack.index(word)
                stack.append(stack[index])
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
                raise ZeroDivisionError("Divide by zero")
            stack.append(a // b)
        elif word == 'DUP':
            if len(stack) < 1:
                raise StackUnderflowError("Insufficient number of items in stack")
            stack.append(stack[-1])
        elif word == 'DROP':
            if len(stack) < 1:
                raise StackUnderflowError("Insufficient number of items in stack")
            stack.pop()
        elif word == 'SWAP':
            if len(stack) < 2:
                raise StackUnderflowError("Insufficient number of items in stack")
            stack[-1], stack[-2] = stack[-2], stack[-1]
        elif word == 'OVER':
            if len(stack) < 2:
                raise StackUnderflowError("Insufficient number of items in stack")
            stack.append(stack[-2])
        elif word.startswith(':'):
            # Define a new word
            definition_start = i + 1
            while i + 1 < len(words) and words[i + 1].upper() != ';':
                i += 1
            if i + 1 >= len(words):
                raise ValueError("Missing ';' after definition")
            definition = ' '.join(words[definition_start:i])
            name = words[1].upper()
            define_word(name, definition, words)
        else:
            raise ValueError(f"Unknown operation: {word}")
        
        i += 1
    
    return stack


def define_word(name, definition, words):
    # Split the definition into parts
    parts = definition.split()
    # Create a lambda function for the definition
    func = eval('lambda ' + ', '.join(parts[:-1]) + ': ' + parts[-1])
    # Store the function in the dictionary
    globals()[name] = func
