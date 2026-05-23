def ten_to_bin(x: int) -> str:

    if x == 0:
        return '0'
    def to_bin(n: int) -> str:

        if n == 0:
            return ""
        return to_bin(n // 2) + str(n % 2)

    return to_bin(x)