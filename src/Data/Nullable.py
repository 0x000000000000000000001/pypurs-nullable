# pypurs: raw
null = None


def nullable(a, r, f):
    return r if a is None else f(a)


def notNull(x):
    return x
