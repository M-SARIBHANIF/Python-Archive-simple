def vowerls(s):
    vowels = "aeiou"
    consonants = "bcdfghjklmnpqrstvwxyz"
    vc = 0
    for i in s.lower():
        if i in vowels:
            vc += 2
        elif i in consonants:
            vc += 1
        else:
            vc += 0
    return vc  

print(vowerls("sdawdaomwpaowkdpiowajhdnq"))
