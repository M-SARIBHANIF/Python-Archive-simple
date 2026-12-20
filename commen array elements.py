# 9. Find common elements between two arrays
def common_elements(a, b):
    return list(set(a) & set(b))

def common_elements(a,b):
    common=[]
    for n in a:
        if n in b:
            common.append(n)
    return common


def common_elements(a, b):
    set_b = set(b)              # O(m) time
    common = []
    for n in a:
        if n in set_b:          # O(1) lookup now
            common.append(n)
            set_b.remove(n)     # Remove to handle limited duplicates
    return common