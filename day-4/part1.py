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
        count += grid[position[0]][position[1]] == "@"

    return count


answer = 0
rows = len(grid)
cols = len(grid[0])

for row in range(rows):
    for col in range(cols):
        if grid[row][col] == "@":
            if get_num_adjacent_rolls(row, col) < 4:
                answer += 1

print(answer)
