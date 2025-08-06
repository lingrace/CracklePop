import sys

def is_divisible_by_three(n: int) -> bool:
    return n % 3 == 0

def is_divisible_by_five(n: int) -> bool:
    return n % 5 == 0

def crackle_pop(n: int) -> list[str]:
    result: list[str] = []
    for i in range(1, n+1):
        s: str = ""
        if is_divisible_by_three(i):
            s += "Crackle"
        if is_divisible_by_five(i):
            s += "Pop"
        
        result.append(s or str(i))
    return result


if __name__ == "__main__":
    if len(sys.argv) > 1:
        n = int(sys.argv[1])
    else:
        n = 100

    print(*crackle_pop(n), sep="\n")
