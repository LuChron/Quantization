def trinary(string):
    decimal_value = 0
    length = len(string)
    
    for i in range(length):
        char = string[length - 1 - i]
        if char not in '012':
            return 0
        
        digit = int(char)
        decimal_value += digit * (3 ** i)
    
    return decimal_value
