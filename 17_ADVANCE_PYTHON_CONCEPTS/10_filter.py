
def is_greater_than_9(x):
    if x > 9:
        return True
    else:
        False  # noqa: B018


a = [1, 2, 4, 5, 612, 34, 234234, 6545]

new = list(filter(is_greater_than_9, a))
new = list(filter(lambda x: x > 9, a))

print(new)
