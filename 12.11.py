def ind_maxlist(a: list) -> int or None:

    if not a:
        return None

    if len(a) == 1:
        return 0

    if a[0] >= a[1 + ind_maxlist(a[1:])]:
        return 0
    else:
        return 1 + ind_maxlist(a[1:])