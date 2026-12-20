# 5. Check if two strings are rotations of each other
def are_rotations(s1, s2):
    return len(s1) == len(s2) and s1 in (s2 + s2)

def is_otation(s1,s2):
    return len(s1)==len(s2) and s1 in (s2+s2)