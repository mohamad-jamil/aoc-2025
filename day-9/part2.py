from collections import deque

coords = []
with open("input.txt") as f:
    for line in f:
        coords.append(tuple(int(n) for n in list(line.split(","))))

bordering_tiles = set()
x0, y0 = coords[0]
for (x1, y1) in coords[1:]:
    if x0 == x1:
        bordering_tiles.update((x0, y) for y in range(min(y0, y1), max(y0, y1) + 1))
    elif y0 == y1:
        bordering_tiles.update((x, y0) for x in range(min(x0, x1), max(x0, x1) + 1))
    x0, y0 = x1, y1

bordering_tiles.update((x0, y) for y in range(min(y0, coords[0][1]), max(y0, coords[0][1]) + 1))

# print(bordering_tiles)
# for i in range(8):
#     for j in range(12):
#         if (j, i) in bordering_tiles:
#             print("X", end="")
#         else:
#             print(".", end="")
#     print()


def compute_inside_tiles():
    xs = [x for x, _ in bordering_tiles]
    ys = [y for _, y in bordering_tiles]

    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)
    min_x -= 1
    min_y -= 1
    max_x += 1
    max_y += 1

    outside = set()
    q = deque()

    start = (min_x, min_y)
    q.append(start)
    outside.add(start)

    while q:
        x, y = q.popleft()
        for x_diff, y_diff in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            idk_x, idk_y = x + x_diff, y + y_diff

            if not (min_x <= idk_x <= max_x and min_y <= idk_y <= max_y):
                continue

            if (idk_x, idk_y) in bordering_tiles or (idk_x, idk_y) in outside:
                continue

            outside.add((idk_x, idk_y))
            q.append((idk_x, idk_y))

    inside = set()
    for x in range(min_x + 1, max_x):
        for y in range(min_y + 1, max_y):
            if (x, y) not in bordering_tiles and (x, y) not in outside:
                inside.add((x, y))

    return inside


def point_is_inside(point, bordering_tiles):
    inside_tiles_cache = compute_inside_tiles(bordering_tiles)
    return point in inside_tiles_cache

def get_area(pt1, pt2):
    return (abs(pt1[0] - pt2[0]) + 1) * (abs(pt1[1] - pt2[1]) + 1)

def good_area(pt1, pt2):
    x1, y1 = pt1
    x2, y2 = pt2


highest_area = 0
for i, pt1 in enumerate(coords):
    for j, pt2 in enumerate(coords):
        if i < j:
            highest_area = max(highest_area, get_area(pt1, pt2))

print(highest_area)