def count(a: int, b: int) -> int:

    if a == 0 or b == 0:
        return 0
    elif a == b:
        return 1

    else:
        if a > b:
            return 1 + count(a - b, b)
        else:
            return 1 + count(a, b - a)
