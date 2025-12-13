import math

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Division by zero")
    return a / b

def square(a):
    return a * a

def square_root(a):
    if a < 0:
        raise ValueError("Negative input")
    return math.sqrt(a)

def log(a):
    if a <= 0:
        raise ValueError("Invalid input for log")
    return math.log(a)

def sin(a):
    return math.sin(a)

def cos(a):
    return math.cos(a)

def percentage(a, b):
    if b == 0:
        raise ValueError("Division by zero")
    return (a / b) * 100