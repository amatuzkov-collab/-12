def maxlist(a: list) -> int or None:

    if not a:
        return None

    if len(a) == 1:
        return a[0]
    return max(a[0], maxlist(a[1:]))