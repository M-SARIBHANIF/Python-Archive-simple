def count_words(s):
    # If the string is empty or only whitespace, return 0
    if s.strip() == "":
        return 0
    
    # Split the string on whitespace and count the resulting parts
    return len(s.split())