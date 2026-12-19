# 9. Bonus Challenges

# 1. Combine a decorator with *args and **kwargs support so it can wrap any function regardless of its parameters.

import logging


def debug_decorator(func):
    def wrapper(*args, **kwargs):
        print("Calling function:", func.__name__)
        print("Positional args:", args)
        print("Keyword args:", kwargs)
        result = func(*args, **kwargs)
        print("Result:", result)
        return result
    return wrapper


@debug_decorator
def show_info(**kwargs):
    return kwargs


print(show_info(name="Alice", age=25, city="Delhi"))


# Implement  __add__ in a  Vector class so that adding two Vector objects returns a new Vector with summed components.

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        if isinstance(other, Vector):
            return Vector(self.x + other.x, self.y + other.y)
        return NotImplemented

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"


v1 = Vector(2, 3)
v2 = Vector(4, 5)
print(v1 + v2)


# Create a small program where invalid user input raises a custom exception, logs the error, and continues execution instead of crashing.


logging.basicConfig(level=logging.ERROR, filename="error_log.txt",
                    format="%(asctime)s - %(levelname)s - %(message)s")


class InvalidInputError(Exception):
    pass


def get_age():
    while True:
        try:
            age = int(input("Enter your age: "))
            if age < 0:
                raise InvalidInputError("Age cannot be negative")
            return age
        except EOFError:
            logging.error("No input received")  # noqa: LOG015
            print("No input received. Exiting gracefully.")
            raise SystemExit
        except ValueError:
            logging.error("Invalid input: age must be a whole number")  # noqa: LOG015
            print("Please enter a valid whole number.")
        except InvalidInputError as e:
            logging.error(str(e))  # noqa: LOG015
            print(e)


age = get_age()
print(f"Your age is: {age}")
