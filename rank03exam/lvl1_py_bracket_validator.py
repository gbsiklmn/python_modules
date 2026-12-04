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

#create dictionary with pairs and empty stack
#then if found the opening bracket append to stack 
#if fount the closing bracket pop from the stack



if __name__ == "__main__":
    print(bracket_validator("[()]"))