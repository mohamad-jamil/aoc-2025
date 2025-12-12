'''
[##.#] (0,2) (2) (1,3) (1,2) (0,3) {11,24,179,9}
(True, True, False, True): [(0,2), (2), (1,3), (1,2), (0,3)]
'''

def get_configuration(conf_str):
    return tuple(int(requirement) for requirement in conf_str.split(","))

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

def min_presses(target, switches):
    n = len(target)
    start = tuple(0 for _ in range(n))

    if start == target:
        return 0

    visited = {start}
    current_level = [start]
    presses = 0

    while current_level:
        presses += 1
        next_level = []

        for state in current_level:
            for sw in switches:
                new_state = list(state)
                valid = True

                for idx in sw:
                    new_state[idx] += 1
                    if new_state[idx] > target[idx]:
                        valid = False
                        break

                if not valid:
                    continue

                new_state = tuple(new_state)
                if new_state == target:
                    return presses

                if new_state not in visited:
                    visited.add(new_state)
                    next_level.append(new_state)

        current_level = next_level

    return None

machines = []
with open("input.txt") as f:
    for line in f:
        components = line.split()
        config = get_configuration(components[-1][1:-1])
        switches = [to_tuple(s) for s in components[1:-1]]
        machines.append((config, switches))

answer = 0
for i, (target, switches) in enumerate(machines):
    print(i)
    presses = min_presses(target, switches)
    answer += presses

print(answer)