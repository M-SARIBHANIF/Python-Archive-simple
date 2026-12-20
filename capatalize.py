def capitalize_string(s):
    letters = {
        'a': 'A', 'b': 'B', 'c': 'C', 'd': 'D', 'e': 'E', 'f': 'F', 'g': 'G', 'h': 'H', 'i': 'I', 'j': 'J', 'k': 'K', 'l': 'L', 'm': 'M', 'n': 'N', 'o': 'O', 'p': 'P', 'q': 'Q', 'r': 'R', 's': 'S', 't': 'T', 'u': 'U', 'v': 'V', 'w': 'W', 'x': 'X', 'y': 'Y', 'z': 'Z'
    }
    caps = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = []
    for char in s:
        if char in caps:
            result.append(char)
        elif char in letters:
            result.append(letters[char])
        else:
            result.append(char)

    return ''.join(result)

print(capitalize_string("Hello world!"))

def ascii_upper(s):
    res = []
    for ch in s:
        code = ord(ch)
        if 97 <= code <= 122:   # 'a'..'z'
            res.append(chr(code - 32))  # convert to 'A'..'Z'
        else:
            res.append(ch)
    return ''.join(res)

def to_uppercase(s):
    result = []
    for char in s:
        if 'a' <= char <= 'z':
            result.append(chr(ord(char) - 32))
        else:
            result.append(char)
    return ''.join(result)


def to_upper(s):
    result=[]
    for ch in s:
        if 'a' <= ch <= 'z':
            result.append(chr(ord(ch) - 32 ))
        else:
            result.append(ch)
    return ''.join(result)

def cap(s):
    result = []
    for ch in s:
        if 'a' <= ch <= 'z':
            result.append(chr(ord(ch)-32))
        else:
            result.append(ch)
    return ''.jouin(result)