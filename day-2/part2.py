line = ""
with open("input.txt") as f:
    line = f.readline()

ranges = line.split(",")
id_ranges = []
for id_range in ranges:
    # temp = list(int(x) for x in id_range.split("-"))
    temp = list(id_range.split("-"))
    id_ranges.append(temp)

answers = set()

def check_repeating(num, length):
    # num: the number we are checking (e.g. 121212)
    # length: the slice we have to take (e.g. 2)
    if len(num) % length != 0:
        return False
    
    slices = set()
    for start in range(0, len(num), length):
        end = start + length
        slices.add(num[start:end])

    return len(slices) == 1


for num1, num2 in id_ranges:
    for i in range(int(num1), int(num2) + 1):
        str_i = str(i)
        length = len(str_i)
        for j in range(1, length//2 + 1):
            if check_repeating(str_i, j):
                print(i)
                answers.add(i)

print(sum(answers))