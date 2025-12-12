lines = []
with open("input.txt") as f:
    for line in f:
        lines.append(line)

separator = lines.index("\n")
fresh_id_ranges = [[int(n) for n in x.strip().split("-")] for x in lines[:separator]]
available_ids = [int(x.strip()) for x in lines[separator+1:]]

def get_id_in_range(id, range):
    return (id - range[0] >= 0 and id - range[1] <= 0)

to_check = len(available_ids)
answer = 0
for idx, id in enumerate(available_ids):
    print(f"{idx} / {to_check}")
    for range in fresh_id_ranges:
        if get_id_in_range(id, range):
            answer += 1
            break

print(answer)