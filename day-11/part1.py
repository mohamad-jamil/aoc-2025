connections = {}
with open("input.txt") as f:
    for line in f:
        components = line.split(":")
        connections[components[0]] = components[1].strip().split(" ")

def count_paths(curr):
    if curr == "out":
        return 1

    total = 0
    for next in connections[curr]:
        total += count_paths(next)
    return total

print(count_paths("you"))