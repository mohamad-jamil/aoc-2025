import math

lines = []
with open("input.txt") as f:
    for line in f:
        lines.append(line)

lines = [list(filter(lambda x: x != "", line.strip().split(" "))) for line in lines]

answer = 0
for i in range(len(lines[0])):
    nums = [int(lines[j][i]) for j in range(len(lines)-1)]
    operator = lines[4][i]
    if operator == "+":
        answer += sum(nums)
    elif operator == "*":
        answer += math.prod(nums)

print(answer)