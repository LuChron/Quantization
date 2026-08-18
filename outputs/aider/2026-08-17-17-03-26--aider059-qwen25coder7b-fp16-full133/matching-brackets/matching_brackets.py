def is_paired(input_string):
    # Dictionary to hold matching pairs
    matching_pairs = {')': '(', '}': '{', ']': '['}
    # Stack to keep track of opening symbols
    stack = []
    
    for char in input_string:
        # If the character is an opening symbol, push it onto the stack
        if char in matching_pairs.values():
            stack.append(char)
        # If the character is a closing symbol
        elif char in matching_pairs:
            # If the stack is empty or the top of the stack doesn't match the corresponding opening symbol, return False
            if not stack or stack[-1] != matching_pairs[char]:
                return False
            # Pop the top of the stack since the pair is matched
            stack.pop()
    
    # If the stack is empty, all pairs were matched; otherwise, there are unmatched opening symbols
    return len(stack) == 0
