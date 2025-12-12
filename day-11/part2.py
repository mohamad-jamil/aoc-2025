from functools import lru_cache

connections = {}
with open("input.txt") as f:
    for line in f:
        components = line.split(":")
        connections[components[0]] = components[1].strip().split(" ")

@lru_cache(None)
def count_paths(curr, has_dac, has_fft):
    if curr == "dac":
        has_dac = True
    if curr == "fft":
        has_fft = True

    if curr == "out":
        if has_dac and has_fft:
            return 1
        else:
            return 0

    total = 0
    for next in connections[curr]:
        total += count_paths(next, has_dac, has_fft)
    return total

print(count_paths("svr", False, False))