line = ""
with open("input.txt") as f:
    line = f.readline()

ranges = line.split(",")
id_ranges = []
for id_range in ranges:
    # temp = list(int(x) for x in id_range.split("-"))
    temp = list(id_range.split("-"))
    id_ranges.append(temp)


answer = 0
for num1, num2 in id_ranges:
    for i in range(int(num1), int(num2) + 1):
        str_i = str(i)
        length = len(str_i)
        if length % 2 == 0:
            if str_i[:length//2] == str_i[length//2:]:
                print(i)
                answer += i

print(answer)