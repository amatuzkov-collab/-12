def function1(x: int) -> int:

    if x <= 1:
        return 0
    if x == 2:
        return 1
    def if_common(n: int, d: int) -> int:

        if d * d > n:
            return 1
        if n % d == 0:
            return 0
        return if_common(n, d + 1)

    return if_common(x, 2)