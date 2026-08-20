def is_paired(input_string):
    # Define a mapping of closing symbols to their corresponding opening symbols
    symbol_pairs = {
        ')': '(',
        '}': '{',
        ']': '['
    }
    
    # Initialize an empty stack to keep track of opening symbols
    stack = []
    
    # Iterate through each character in the input string
    for char in input_string:
        # If the character is an opening symbol, push it onto the stack
        if char in symbol_pairs.values():
            stack.append(char)
        # If the character is a closing symbol
        elif char in symbol_pairs:
            # If the stack is empty or the top of the stack does not match the corresponding opening symbol, return False
            if not stack or stack[-1] != symbol_pairs[char]:
                return False
            # Otherwise, pop the top of the stack
            stack.pop()
    
    # If the stack is empty, all symbols were balanced; otherwise, return False
    return len(stack) == 0
