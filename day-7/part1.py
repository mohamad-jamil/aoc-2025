lines = []
with open("input.txt") as f:
    for line in f:
        lines.append(line)

lines = [list(l.strip()) for l in lines]

def find_s():
    for row in range(len(lines)):
        for col in range(len(lines[row])):
            if lines[row][col] == "S":
                return [row, col]
            
def find_splitters():
    splitters = []
    for row in range(len(lines)):
        for col in range(len(lines[row])):
            if lines[row][col] == "^":
                splitters.append([row, col])

    return splitters
            
# MY THOUGHT PROCESS
# Go from row 1
# For every beam coord in the row above:
#   If current element is ".", then this becomes a beam coord
#   If current element is "^", then left and right becomes beam coords

splitters_used = set()
beam_coords = [find_s()]
for row in range(1, len(lines)):
    for col in range(len(lines[0])):
        if [row-1, col] in beam_coords:
            if lines[row][col] == "^":
                beam_coords.append([row, col-1])
                beam_coords.append([row, col+1])
                splitters_used.add((row, col))
            else:
                beam_coords.append([row, col])

print(len(splitters_used))
