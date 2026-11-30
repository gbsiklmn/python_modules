def bracket_validator(s: str) -> bool:
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for c in s:
        if c in "([{":
            stack.append(c)
        elif c in pairs:
            if stack == []:
                return False
            top = stack.pop()
            if top != pairs[c]:
                return False
    if stack == []:
        return True
    return False

if __name__ == "__main__":
    print(bracket_validator("()[]{}"))