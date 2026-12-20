def majority_element(nums):
    count = 0
    candidate = None
    
    for num in nums:
        if count == 0:
            candidate = num
        count += (1 if num == candidate else -1)
    
    return candidate

def most_occuring(n):
    count = 0
    candidate = None

    for n in n:
        if count == 0:
            candidate = n
        count += (1 if n == candidate else -1)
    return candidate