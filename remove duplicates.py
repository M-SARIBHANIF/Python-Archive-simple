def remove_duplicates(nums):
    result = []
    for n in nums:
        if n not in result:
            result.append(n)
    return result

def remove_duplicates(nums):
    seen = set()
    result = []
    for n in nums:
        if n not in seen:
            result.append(n)
            seen.add(n)
    return result