grid = []
with open("input.txt") as f:
    for line in f:
        grid.append(line.strip())

grid = [list(row) for row in grid]

def get_num_adjacent_rolls(row, col):
    positions = [
        (row-1, col-1),
        (row-1, col),
        (row-1, col+1),
        (row, col-1),
        (row, col+1),
        (row+1, col-1),
        (row+1, col),
        (row+1, col+1),
    ]
    positions = [position for position in positions if not position[0] < 0 and not position[1] < 0 and not position[0] >= len(grid) and not position[1] >= len(grid[0])]

    count = 0
    for position in positions:
        is_roll = grid[position[0]][position[1]] == "@"
        if is_roll:
            count += 1

    return count


answer = 0
rows = len(grid)
cols = len(grid[0])


to_remove = []
for row in range(rows):
    for col in range(cols):
        if grid[row][col] == "@":
            if get_num_adjacent_rolls(row, col) < 4:
                to_remove.append([row, col])
                answer += 1

while to_remove != []:
    print(f"Removing {len(to_remove)} rolls")
    for row, col in to_remove:
        grid[row][col] = "."

    to_remove = []
    for row in range(rows):
        for col in range(cols):
            if grid[row][col] == "@":
                if get_num_adjacent_rolls(row, col) < 4:
                    to_remove.append([row, col])
                    answer += 1

print(answer)
