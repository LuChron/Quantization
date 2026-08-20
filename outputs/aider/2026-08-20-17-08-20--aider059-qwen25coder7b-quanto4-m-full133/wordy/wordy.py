def answer(question):
    question = question.replace('?', '').replace('.', '')
    words = question.split()
    
    if len(words) < 4:
        raise ValueError("syntax error")
    
    result = int(words[2])
    i = 3
    
    while i < len(words):
        operation = words[i]
        if operation == 'plus':
            result += int(words[i + 1])
        elif operation == 'minus':
            result -= int(words[i + 1])
        elif operation == 'multiplied':
            result *= int(words[i + 1])
        elif operation == 'divided':
            if words[i + 1] != 'by':
                raise ValueError("syntax error")
            result //= int(words[i + 2])
        else:
            raise ValueError("unknown operation")
        
        i += 2
    
    return result
