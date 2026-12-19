while True:
    try:
        a = int(input("Enter no a:"))
        b = int(input("Enter no b:"))
        print(f"The sum is {a / b}")

    except Exception as e:
        print(f"Some error occurred! {e} ")
