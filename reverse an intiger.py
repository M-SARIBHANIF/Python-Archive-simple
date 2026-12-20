def reverse_integer(x):
    reversed_num = 0
    while n > 0:
        digit = n % 10                    # Extract last digit
        reversed_num = reversed_num * 10 + digit  # Append to result
        n = n // 10
    return reversed_num

def reverse_integer(x):
    if x < 0:
        return -reverse_integer(-x)  # Optional: handle negative (see note below)
    
    reversed_num = 0
    n = x                            # Use the input correctly
    
    while n > 0:
        digit = n % 10
        reversed_num = reversed_num * 10 + digit
        n = n // 10
    
    return reversed_num

def reversed_no(n):
    if n <= 0:
        return False
    reversed = 0
    while n > 0:
        digit = n % 10
        reversed = reversed *10 + digit
        n //= 10
    return reversed 