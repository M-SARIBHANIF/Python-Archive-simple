# 3. Armstrong number
def is_armstrong(n):
    original = n
    digits = []
    while n > 0:
        digits.append(n % 10)
        n //= 10
    power = len(digits)
    return original == sum(d ** power for d in digits)



def armstrong(n):
    original = n
    digit = []
    while n > 0:
        digit.append(n%10)
        n//=10
    power = len(digit)
    return original == sum(d**power for d in digit)
  