def missing(n):
    missing = []
    num_set = set(n)

    for i in range(1, len(n)+1):
        if i not in num_set:
            missing.append(i)
    return missing
    