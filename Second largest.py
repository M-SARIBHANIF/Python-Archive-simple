def second_largest(arr):
    if len(arr) < 2:
        return -1
    
    first = float('-inf')   # Largest
    second = float('-inf')  # Second largest
    
    for num in arr:
        if num > first:
            second = first
            first = num
        elif num > second and num < first:  # Important: num != first (distinct)
            second = num
    
    return second if second != float('-inf') else -1

def sec_largest(a):
    if len(a) < 2:
        return False
    first = 0
    second = 0
    for n in a:
        if n > first:
            second = first
            first = n
        elif first > n > second:
            second = n
    return first, second 