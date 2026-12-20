def char_freq(s):
    freq = {}
    for c in s:
        if c not in freq:
            freq[c] = 1
        else:
            freq[c] += 1
    return freq

def char_freq(c):
    freq = {}
    for n in c:
        if n not in freq:
            freq[c] = 1
        else:
             freq[c] = +1
    return freq