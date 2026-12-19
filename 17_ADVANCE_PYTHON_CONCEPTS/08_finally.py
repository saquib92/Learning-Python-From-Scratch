a = int(input("Enter no a:"))
b = int(input("Enter no b:"))


def divide(a, b):

    try:
        c = a/b
        print(c)
        return c

    except Exception as e:
        print(e)
        return None
    # This is always executed no matter if try completely executes or not
    # if we write simply print with out finally and the try and exception block returns some value then print will not execute but if it is under the finally block it will always executed
    # finally:
        print("This is always executed")


divide(a, b)
