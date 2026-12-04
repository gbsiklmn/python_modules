def sort_key(s: str) -> tuple:
    lowered = s.lower()
    vowels = 0
    for c in lowered:
        if c in "aeiou":
            vowels += 1
    return(len(s), lowered, vowels)

def cryptic_sorter(strings: list[str]) -> list[str]:
    result = list(strings)
    n = len(result)
    for i in range(n):
        for j in range(n - 1):
            if sort_key(result[j]) > sort_key(result[j + 1]):
                temp = result[j]
                result[j] = result[j + 1]
                result[j+ 1] = temp
    return result

# "Make a tuple key: length, lowercase, vowels." 
# and "Bubble sort: n passes, compare neighbours, swap if left > right."

if __name__ == "__main__":
    print(cryptic_sorter(["apple", "cat", "banana", "dog", "elephant"]))