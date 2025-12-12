import math

lines = []
with open("input.txt") as f:
    for line in f:
        lines.append(line)

lines = [list(line.rstrip("\n")) for line in lines]

operators = lines[4]
length = 0
lengths = []
print(operators)
for i, c in enumerate(operators):
    if i != len(operators) - 1:
        if operators[i+1] == " ":
            length += 1
        else:
            lengths.append(length)
            length = 0
    else:
        lengths.append(length + 1)

# print(lengths)

operators = list(filter(lambda x: x != " ", operators))
print(lengths)
lines = lines[:4]
idx = 0
answer = 0
for problem in range(1000):
    num_columns = lengths[problem]
    operands = []
    for i in range(num_columns):
        # print(f"num_columns: {num_columns}")
        num = int(''.join([line[idx] for line in lines]))
        operands.append(num)
        idx += 1
    idx += 1

    operator = operators[problem]
    if operator == "+":
        answer += sum(operands)
    elif operator == "*":
        answer += math.prod(operands)

print(answer)