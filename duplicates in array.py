# 8. Check if array contains duplicates
def has_duplicates(arr):
    return len(arr) != len(set(arr))

def has_dup():
    arr = [1, 2, 3, 4, 2]

    has_duplicate = False

    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] == arr[j]:
                print(arr[i],arr[j])
                break
        return 
    
def find_duplicates(arr):
    seen = set()
    duplicates = set()
    
    for num in arr:
        if num in seen:
            duplicates.add(num)
        else:
            seen.add(num)
            
    return list(duplicates)