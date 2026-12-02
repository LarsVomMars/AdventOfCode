INPUT = open("input").read().strip()

PATTERN = "roygbv"
LEN = len(PATTERN)


def p1(path):
    pos = 0
    for c in path:
        pos += ((PATTERN.index(c) + 6 - (pos % 6)) % 6) or LEN
    return pos


def sort_path(path):
    return sorted(path, key=lambda x: 0 if x == "r" else 6 - PATTERN.index(x))

def p2(path):
    sorted_path = sort_path(path)
    return p1(sorted_path)


print("1:", p1(INPUT))
print("2:", p2(INPUT))
