class StackUnderflowError(Exception):
    """Exception raised when Stack is not full.
       message: explanation of the error.
    """
    def __init__(self, message):
        self.message = message


definitions = {}  # Define the dictionary to store word definitions


def evaluate(input_data):
    stack = []
    
    if isinstance(input_data, str):
        words = input_data.upper().split()
    elif isinstance(input_data, list):
        words = input_data
    else:
        raise TypeError("Input must be a string or a list of tokens")
    
    i = 0
    while i < len(words):
        word = words[i]
        
        if word.isdigit():
            stack.append(int(word))
        elif word.isalpha():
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
            else:
                # Define a new word
                if i + 2 >= len(words) or words[i + 1] != ';' or words[i + 2].upper() != word:
                    raise ValueError(f"Invalid definition for word '{word}'")
                
                definition = words[i + 3:]
                definitions[word] = definition
                i += 3
        elif word in '+-*/':
            if len(stack) < 2:
                raise StackUnderflowError("Not enough elements on the stack for arithmetic operation")
            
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
        else:
            raise ValueError(f"Unknown word '{word}'")
        
        i += 1
    
    return stack
