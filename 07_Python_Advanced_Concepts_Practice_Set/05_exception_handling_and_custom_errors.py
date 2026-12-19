# 5. Exception Handling and Custom Errors


class NegativeNumberError(Exception):
    pass


try:
    n = int(input("Enter a number: "))
    if n < 0:
        raise NegativeNumberError("Negative numbers are not allowed")
    c = 100 / n
    print(f"100 divided by {n} is {c}")
except ValueError:
    print("ValueError: Please enter a valid integer.")
except ZeroDivisionError:
    print("ZeroDivisionError: Cannot divide by zero.")
except NegativeNumberError as e:
    print(f"NegativeNumberError: {e}")
except Exception as e:
    print(f"Some error occurred: {e}")
