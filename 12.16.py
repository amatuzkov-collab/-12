def ten_to_n(x: int, n: int) -> str:

    digits = "0123456789ABCDEF"
    def to_n(num: int) -> str:

        if num < n:
            return digits[num]
        return to_n(num // n) + digits[num % n]

    return to_n(x)
