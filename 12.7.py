def nod(a: int, b: int) -> int:

    if b == 0:
        return a
    else:
        return nod(b, a % b)