def rotate_array(arr, k):
    n = len(arr)
    k %= n
    return arr[-k:] + arr[:-k]

# Example
print("Rotated array:", rotate_array([1,2,3,4,5], 2))