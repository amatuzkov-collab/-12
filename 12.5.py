def mod_number(a: int, b: int) -> int:

    if a < b:
        return a
    else:
        return mod_number(a-b, b)