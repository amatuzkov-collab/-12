def simmetr(s: str, i: int, j: int) -> bool:

    left = i - 1
    right = j - 1

    def checking(l: int, r: int) -> bool:

        if l >= r:
            return True
        if s[l] != s[r]:
            return False
        return checking(l + 1, r - 1)

    return checking(left, right)