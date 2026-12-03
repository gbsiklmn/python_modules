def bracket_validator(s: str) -> bool:
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for c in s:
        if c in "([{":
            stack.append(c)
        if c in ")]}":
            if stack == []:
                return False
            openbracket = stack.pop() # only opening bracket
            if openbracket != pairs[c]: #it checks the value
                return False

    if stack == []:
        return True
    return False

if __name__ == "__main__":
    print(bracket_validator("[()]"))