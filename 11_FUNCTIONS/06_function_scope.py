z = 8 # z is global variable

def sum(a, b):
    # a and b are local variables cannot be accessed outside the function
    c = a + b 
    z = 1 # it creates a local variable called z which is destroyed after this function returns  # noqa: F841
    return c # all the variables a, b, c gets destroyed after returning the value it keeps variables until it returns values.


def greet():
    z = 32 # z is local variable here 
    print(f"hello {z}")

print(sum(1, 2))
# print(c) compile time error gives c is not defined but it is in function sum but now read above cmt
print(z)