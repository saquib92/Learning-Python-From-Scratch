class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def sum(self, p):
        return Point((self.x + p.x), (self.y + p.y))

    def print_point(self):
        print(f"Point coordinates: ({self.x}, {self.y})")

    def __add__(self, p):
        # another way to add two points using operator overloading
        return Point((self.x + p.x), (self.y + p.y))


p1 = Point(2, 3)
p2 = Point(4, 5)
p3 = p1.sum(p2)
p3.print_point()  # prints "Point coordinates: (6, 8)"

p4 = p1 + p2  # we overloaded the + operator by writing a __add__, using the overloaded + operator
# prints "Point coordinates: (6, 8)"
print(f"Point coordinates: ({p4.x}, {p4.y})")
