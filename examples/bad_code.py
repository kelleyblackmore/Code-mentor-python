"""Example of code that needs improvement."""

def add(a,b):
    return a+b

def get_evens(numbers):
    result = []
    for n in numbers:
        if n % 2 == 0:
            result.append(n)
    return result

def divide(a, b):
    try:
        return a/b
    except:
        return None

def greet(name):
    return 'Hello, ' + name + '!'

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def print_info(self):
        print('Name: ' + self.name + ', Age: ' + str(self.age))
