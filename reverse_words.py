def reverse_sentence(sentence):
    words = sentence.split()
    reversed = words[::-1]
    return " ".join(reversed)

# 8. Reverse words in a sentence
def reverse_words(sentence):
    return ' '.join(sentence.split()[::-1])

# 1. Reverse a string
def reverse_string(s):
    return s[::-1]  # or ''.join(reversed(s)) or s[::-1]