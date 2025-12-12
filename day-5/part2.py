lines = []
with open("input.txt") as f:
    for line in f:
        lines.append(line)

separator = lines.index("\n")
fresh_id_ranges = [[int(n) for n in x.strip().split("-")] for x in lines[:separator]]

# print(fresh_id_ranges)
# to_check = len(fresh_id_ranges)

# checked = set()
# for idx, id_range in enumerate(fresh_id_ranges):
#     i, j = id_range
#     print(f"{idx} / {to_check}")
#     for n in range(i, j+1):
#         checked.add(n)

# print(len(checked))

def custom_sort(a, b):
    if a[0] > b[0]:
        return -1
    elif a[0] == b[0]:
        if a[1] > b[1]:
            return 1
        else:
            return -1
    else:
        return 1
    
fresh_id_ranges = sorted(fresh_id_ranges, key=lambda x: (x[0], x[1]))
# print(fresh_id_ranges)
prev_low = 0
prev_high = 0
combined_id_ranges = []
for id_range in fresh_id_ranges:
    current_low, current_high = id_range
    if current_low <= prev_high:
        prev_high = max(prev_high, current_high)
    else:
        combined_id_ranges.append([prev_low, prev_high])
        prev_low = current_low
        prev_high = current_high

combined_id_ranges.append([prev_low, prev_high])
combined_id_ranges = combined_id_ranges[1:]
answer = 0

for i, j in combined_id_ranges:
    answer += (j - i + 1)

print(combined_id_ranges)
print(answer)