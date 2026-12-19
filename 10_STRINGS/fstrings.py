# string formatting

# old way

template = "Dear {} you are awesome. Take this {}$ bag"

a = "John"
a1 = 10000

b = "Jack"
b1 = 1000

c = "Marie"
c1 =300

s1 = template.format(a, a1)
s2 = template.format(b, b1)
s3 = template.format(c, c1)

print(s1)
print(s2)
print(s3)
print("\n")

# new way

print(f"{a} you are awesome. Take this {a1}$ bag")