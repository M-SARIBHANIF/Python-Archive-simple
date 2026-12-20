def isValid(s: str) -> bool:
    stack = []

    for char in s:
        # Opening brackets → push to stack
        if char == '(' or char == '[' or char == '{':
            stack.append(char)
        
        # Closing brackets → check if top matches
        elif char == ')':
            if stack and stack[-1] == '(':
                stack.pop()
            else:
                return False
        elif char == ']':
            if stack and stack[-1] == '[':
                stack.pop()
            else:
                return False
        elif char == '}':
            if stack and stack[-1] == '{':
                stack.pop()
            else:
                return False
        
        # Ignore all other characters (like $)
        else:
            continue

    # If stack empty → all brackets matched
    return len(stack) == 0