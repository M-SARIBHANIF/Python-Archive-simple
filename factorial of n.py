def factorial(n):
    if n < 0:
        return None          # Negative numbers don't have factorial
    result = 1               # Start with 1 (neutral element for multiplication)
    for i in range(1, n + 1):
        result *= i          # Multiply result by 1, 2, 3, ..., n
    return result


def factorial(n):
    if n < 0:
        return None
    result = 1
    for i in range(1, n+1):
        result *=i
    return result