from functools import lru_cache
lines = []
with open("input.txt") as f:
    for line in f:
        lines.append(line)

lines = [list(l.strip()) for l in lines]

def find_s():
    for row in range(len(lines)):
        for col in range(len(lines[row])):
            if lines[row][col] == "S":
                return (row, col)

# Recursion (advance_timeline):
# Base case?? returning 1 at the end of a timeline
# If above is beam in current timeline:
#   If current is ".":
#       Update beam_coords normally
#   If current is "^":
#       Create new timeline (one with left added and one with right added)

timelines = 0

@lru_cache(None)
def advance_timeline(beam_coords, row):
    global timelines
    
    if row == len(lines) - 1:
        timelines += len(beam_coords)
        return
    
    new_beams = set()
    for col, value in enumerate(lines[row]):
        if col in beam_coords:
            if value == "^":
                if col-1 >= 0:
                    advance_timeline({col-1}, row+1)
                if col+1 < len(lines[row]):
                    advance_timeline({col+1}, row+1)
            else:
                advance_timeline({col}, row+1)


beam_coords = {70}
advance_timeline(beam_coords, 1)
print(timelines)