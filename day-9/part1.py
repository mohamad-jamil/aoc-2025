coords = []
with open("input.txt") as f:
    for line in f:
        coords.append(tuple(int(n) for n in list(line.split(","))))

def get_area(pt1, pt2):
    return (abs(pt1[0] - pt2[0]) + 1) * (abs(pt1[1] - pt2[1]) + 1)

highest_area = 0
for i, pt1 in enumerate(coords):
    for j, pt2 in enumerate(coords):
        if i < j:
            highest_area = max(highest_area, get_area(pt1, pt2))

print(highest_area)