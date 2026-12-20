def find_anagrams(word, words_list):
    target = sorted(word)
    result = []
    for w in words_list:
        if sorted(w) == target:
            result.append(w)
    return result

word = "listen" 
words = ["enlist", "google", "inlets", "banana", "silent"] 
def are_anagrams(a, b):
    a=a.lower()
    b=b.lower() 
    if len(a) != len(b): 
        return False 
    for ch in a: 
        if a.count(ch) != b.count(ch): 
            return False 
    return True 
anagrams = [w for w in words if are_anagrams(word, w)] 
print(anagrams)

def anagram(a,b):
    a=a.lower()
    b=b.lower()
    if len(a) != len(b):
        return print('not an anagram')
    for ch in a:
        if a.count(ch) != b.count(ch):
            return print('not an anagram')
    return print('Is an anagram')

word_A = 'cat'
word_B = 'tac'
anagram(word_A,word_B)

def anagram(a,b):
    a = a.lower()
    b = b.lower() 
    if len(a) != len(b):
        return False
    for ch in a:
        if a.count(ch) != b.count(ch):
            return False
    return print('Is an anagram')