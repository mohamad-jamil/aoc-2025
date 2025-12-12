import math

shapes = {}
with open("input.txt") as f:
    blocks = f.read().strip().split("\n\n")

trees = blocks[-1]
trees = [part.strip().split(":") for part in trees.splitlines()]
trees = [[p1.strip(), p2.strip()] for p1, p2 in trees]

blocks = blocks[:-1]
for block in blocks:
    lines = block.splitlines()
    key = int(lines[0].rstrip(":"))
    grid = [list(row) for row in lines[1:4]]
    shapes[key] = grid

answer = 0
for grid_shape, presents in trees:
    available = math.prod([int(x) for x in grid_shape.split("x")])
    needed = 0
    for i, count in enumerate(presents.split(" ")):
        count = int(count)
        needed += (count * [x for xs in shapes[i] for x in xs].count("#"))
    
    # print(f"Available: {available}, Needed: {needed}")
    if needed <= available:
        print(f"Free: {available - needed}")
        answer += 1
    else:
        print(f"Over: {needed - available}")

print(answer)