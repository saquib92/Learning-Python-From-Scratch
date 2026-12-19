# in combined args and kwargs rule is we have to use args first and than kwargs


def func1(*args, **kwargs):
    print(args)
    print(kwargs)


func1(1, 2, 3, 4, jack=34, saquib=454)
