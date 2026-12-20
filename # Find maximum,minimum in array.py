# Find maximum in array without built-in functions
def find_max(arr):
    if not arr:  # Handle empty array
        return None
    
    maximum = arr[0]  # Start with first element
    for num in arr:
        if num > maximum:
            maximum = num
    return maximum


# Find minimum in array without built-in functions
def find_min(arr):
    if not arr:  # Handle empty array
        return None
    
    minimum = arr[0]  # Start with first element
    for num in arr:
        if num < minimum:
            minimum = num
    return minimum


def max_min(arr):
    if not arr:
        return print("array is empty")
    for num in arr:
        maximum = float('-inf')
        if num > maximum:
            maximum = num
    return maximum

def max_min(arr):
    if not arr:
        return print('array is empty')
    for num in arr:
        max = float('-inf')
        min = float('-inf')
        if num > max:
            max = num
        if num < min:
            min = num
    return max,min


arr = [1,2,3,4,5,6]  #6
min,max = max_min(arr)
print('Result', max, min)

