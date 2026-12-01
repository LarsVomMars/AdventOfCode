from collections import Counter

INPUT = list(map(int, open("input").readlines()))


def all():
    counter = Counter(INPUT)
    nums = [x[0] for x in counter.most_common()]
    return nums[0] * nums[1] * nums[2], nums[-1] * nums[-2] * nums[-3]


p1, p2 = all()

print("1:", p1)
print("2:", p2)
