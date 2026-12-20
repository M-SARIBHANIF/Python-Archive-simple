def max_consecutive_ones(s):
    count = 0
    max_count = 0
    
    for ch in s:
        if ch == '1':
            count += 1
            if count > max_count:
                max_count = count
        else:
            count = 0
    
    return max_count


def max_count(s):
    count = 0
    max_count = 0
    for ch in s:
        if ch == 1:
            coutn += 1
            if count > max_count:
                max_count = count
        else:
            count = 0
    return max_count


def max_1s(s):
    count = 0
    max = 0
    for n in s:
        if n == 1:
            count+=1
            if max < count:
                max = count
        else: 
            count = 0
    return count 