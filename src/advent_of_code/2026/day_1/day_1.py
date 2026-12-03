from collections import defaultdict

with open("./day_1_input.txt") as f:
    input = [int(line) for line in f]

def solution(input: list[int], part:int) -> int:
    if part == 1:
        reverse = True
    elif part == 2:
        reverse = False
    else:
        raise ValueError
    counts = defaultdict(int)
    for x in input:
        counts[x] += 1
    sorted_counts = sorted(counts, key=counts.get, reverse=reverse)
    result = sorted_counts[0] * sorted_counts[1] * sorted_counts[2]
    return result

print(solution(input, part=1))
print(solution(input, part=2))
