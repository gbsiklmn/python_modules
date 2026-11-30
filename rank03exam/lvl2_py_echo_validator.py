def echo_validator(text: str) -> bool:
    cleaned = ""
    for c in text:
        if c.isalpha():
            cleaned = cleaned + c.lower()
    if cleaned == "":
        return False
    return cleaned == cleaned[::-1]