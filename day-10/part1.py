'''
[##.#] (0,2) (2) (1,3) (1,2) (0,3) {11,24,179,9}
(True, True, False, True): [(0,2), (2), (1,3), (1,2), (0,3)]
'''

from itertools import combinations

def get_configuration(conf_str):
    return tuple(c == "#" for c in conf_str)

def to_tuple(s):
    return tuple(map(int, s.strip("()").split(",")))

def odd_occurrences(switches_tuple):
    odd = set()
    for switches in switches_tuple:
        for n in switches:
            if n in odd:
                odd.remove(n)
            else:
                odd.add(n)
    return odd

machines = []
with open("input.txt") as f:
    for line in f:
        components = line.split()
        config = get_configuration(components[0][1:-1])
        switches = [to_tuple(s) for s in components[1:-1]]
        machines.append((config, switches))

answer = 0
for configuration, switches in machines:
    target_indices = {i for i, v in enumerate(configuration) if v}
    if not target_indices:
        continue

    found = False
    for presses in range(1, len(switches) + 1):
        for comb in combinations(switches, presses):
            effect = odd_occurrences(comb)
            if effect == target_indices:
                answer += presses
                found = True
                break
        if found:
            break

print(answer)