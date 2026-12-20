# 5. Swap two numbers without temp
def swap(a, b):
    a = a ^ b
    b = a ^ b
    a = a ^ b
    return a, b