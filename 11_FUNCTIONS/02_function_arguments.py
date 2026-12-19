# default argument

def add(a, b, plus=0):
    x = a + b + plus
    return x


c = add(1, 2, 4)
print(c)

# key word argument

d = add(b=4, a=1, plus=2)
print(d)