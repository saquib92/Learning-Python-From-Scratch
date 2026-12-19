try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    print("What kind of operation youb want to perform? Press + for addition, - for substraction, * for multiplication, / for division")

    o = input("Enter operation: ")
    match o:
        case "+":
            print(f'Result is : {a + b}')
        case '-':
            print(f'Result is : {a - b}')
        case '*':
            print(f'Result is : {a * b}')
        case '/':
            print(f'Result is : {a / b}')
        case default:
            print("Invalid operation. Please enter a valid operation.")


except ValueError:
    print("Invalid input. Please enter valid integers.")
