def print_fib_series(n):
    # Edge case: n should be positive
    if n <= 0:
        print("Please enter a positive number")
        return
    
    # Start with the first two Fibonacci numbers
    a, b = 0, 1
    
    # Loop exactly n times to print n numbers
    for i in range(n):
        print(a, end=' ')   # Print current Fibonacci number
        a, b = b, a + b      # Update: move to next two numbers
    
    print()  # Print a newline at the end for clean output

def printfirst_n_fib_numbers(n):
    if n <=0:
        print('please enter a positive no')
        return 
    a , b = 0, 1
    for i in range(n):
        print(a,end='')
        a,b = b, a+b
    print()