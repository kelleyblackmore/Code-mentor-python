"""Example of well-written Python code following best practices."""

def add(a: int, b: int) -> int:
    """Return the sum of two integers."""
    return a + b


def get_evens(numbers: list[int]) -> list[int]:
    """Return only even numbers from the input list."""
    return [n for n in numbers if n % 2 == 0]


def divide(a: float, b: float) -> float | None:
    """Divide two numbers safely, returning None if division by zero."""
    try:
        return a / b
    except ZeroDivisionError:
        return None


def greet(name: str) -> str:
    """Return a greeting message for the given name."""
    return f'Hello, {name}!'


class Person:
    """Represent a person with name and age."""

    def __init__(self, name: str, age: int) -> None:
        """Initialize a person with name and age."""
        self.name = name
        self.age = age

    def print_info(self) -> None:
        """Print person's information."""
        print(f'Name: {self.name}, Age: {self.age}')
