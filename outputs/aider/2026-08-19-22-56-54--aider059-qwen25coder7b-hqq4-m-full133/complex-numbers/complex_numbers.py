import math

class ComplexNumber:
    def __init__(self, real, imaginary):
        self.real = real
        self.imaginary = imaginary

    def __eq__(self, other):
        if isinstance(other, ComplexNumber):
            return self.real == other.real and self.imaginary == other.imaginary
        return False

    def __add__(self, other):
        if isinstance(other, ComplexNumber):
            return ComplexNumber(self.real + other.real, self.imaginary + other.imaginary)
        elif isinstance(other, (int, float)):
            return ComplexNumber(self.real + other, self.imaginary)
        raise TypeError("Unsupported operand type(s) for +: 'ComplexNumber' and '{}'".format(type(other).__name__))

    def __sub__(self, other):
        if isinstance(other, ComplexNumber):
            return ComplexNumber(self.real - other.real, self.imaginary - other.imaginary)
        elif isinstance(other, (int, float)):
            return ComplexNumber(self.real - other, self.imaginary)
        raise TypeError("Unsupported operand type(s) for -: 'ComplexNumber' and '{}'".format(type(other).__name__))

    def __mul__(self, other):
        if isinstance(other, ComplexNumber):
            real_part = self.real * other.real - self.imaginary * other.imaginary
            imag_part = self.real * other.imaginary + self.imaginary * other.real
            return ComplexNumber(real_part, imag_part)
        elif isinstance(other, (int, float)):
            return ComplexNumber(self.real * other, self.imaginary * other)
        raise TypeError("Unsupported operand type(s) for *: 'ComplexNumber' and '{}'".format(type(other).__name__))

    def __truediv__(self, other):
        if isinstance(other, ComplexNumber):
            denominator = other.real**2 + other.imaginary**2
            if denominator == 0:
                raise ZeroDivisionError("Cannot divide by zero")
            real_part = (self.real * other.real + self.imaginary * other.imaginary) / denominator
            imag_part = (self.imaginary * other.real - self.real * other.imaginary) / denominator
            return ComplexNumber(real_part, imag_part)
        elif isinstance(other, (int, float)):
            denominator = other**2
            if denominator == 0:
                raise ZeroDivisionError("Cannot divide by zero")
            real_part = self.real / denominator
            imag_part = self.imaginary / denominator
            return ComplexNumber(real_part, imag_part)
        raise TypeError("Unsupported operand type(s) for /: 'ComplexNumber' and '{}'".format(type(other).__name__))

    def __abs__(self):
        return math.sqrt(self.real**2 + self.imaginary**2)

    def conjugate(self):
        return ComplexNumber(self.real, -self.imaginary)

    def exp(self):
        exp_real = math.exp(self.real)
        cos_imag = math.cos(self.imaginary)
        sin_imag = math.sin(self.imaginary)
        return ComplexNumber(exp_real * cos_imag, exp_real * sin_imag)

    def __radd__(self, other):
        if isinstance(other, (int, float)):
            return ComplexNumber(other + self.real, self.imaginary)
        raise TypeError("Unsupported operand type(s) for +: '{}' and 'ComplexNumber'".format(type(other).__name__))

    def __rmul__(self, other):
        if isinstance(other, (int, float)):
            return ComplexNumber(other * self.real, other * self.imaginary)
        raise TypeError("Unsupported operand type(s) for *: '{}' and 'ComplexNumber'".format(type(other).__name__))

    def __rsub__(self, other):
        if isinstance(other, (int, float)):
            return ComplexNumber(other - self.real, -self.imaginary)
        raise TypeError("Unsupported operand type(s) for -: '{}' and 'ComplexNumber'".format(type(other).__name__))

    def __rtruediv__(self, other):
        if isinstance(other, (int, float)):
            denominator = other**2
            if denominator == 0:
                raise ZeroDivisionError("Cannot divide by zero")
            real_part = self.real / denominator
            imag_part = self.imaginary / denominator
            return ComplexNumber(real_part, imag_part)
        raise TypeError("Unsupported operand type(s) for /: '{}' and 'ComplexNumber'".format(type(other).__name__))
