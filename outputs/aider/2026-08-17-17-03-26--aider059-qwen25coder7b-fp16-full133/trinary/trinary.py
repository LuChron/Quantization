def trinary(string):
    if not all(char in '012' for char in string):
        return 0
    
    decimal_value = 0
    length = len(string)
    
    for i, char in enumerate(string):
        digit = int(char)
        power = length - i - 1
        decimal_value += digit * (3 ** power)
    
    return decimal_value
