def very_slow_func():
    print("Something.....")
    print("Something.....")
    print("Something.....")
    print("Something.....")
    print("Something.....")
    return 70


# a = very_slow_func()
# if ((a := very_slow_func()) > 10):  # using walrus operator ( ":=" ) to optimize code
#     print(a)
# else:
#     print("Its not getting than 10")

#  It allows you to assign a value to a variable and return that value within a single expression, combining what would typically be two separate steps.


while (data := input("Enter the value: ")):
    print(data)
    if data == 'q':
        break
