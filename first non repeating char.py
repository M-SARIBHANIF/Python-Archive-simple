def first_unique_char(s: str):
    freq = {}
    for c in s:
        if c not in freq.keys():
            freq[c] = 1
        else:
            freq[c] += 1

    for i in range(len(s)):
        if freq[s[i]] == 1:
            return s[i]
    return None

def fnrc(s):
    freq = {}
    for ch in s:
        if ch not in freq:
            freq[ch] = 1
        else:
            freq[ch] +=1
    for i in range(len(s)):
        if freq[s[i]] == 1:
            return s[i]
    return None