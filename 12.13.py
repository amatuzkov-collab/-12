def odd_list(a: list, n: int) -> list:
    if n == 0:
        return []

    rest = odd_list(a[1:], n - 1)

    if a[0] % 2 == 0:
        return [a[0]] + rest
    else:
        return rest

print(odd_list([1,2,4,9,18,13,12],7))