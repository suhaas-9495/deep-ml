def typical_person(salaries):
    if not salaries:
        return 0.0
    s = sorted(salaries)
    n = len(s)
    mid = n // 2
    if n % 2 == 1:
        return float(s[mid])
    return (s[mid-1] + s[mid]) / 2.0
