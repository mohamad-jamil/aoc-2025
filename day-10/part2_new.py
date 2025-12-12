import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

def get_switches(switches_str, length):
    switches = []
    for switch_str in switches_str:
        switch_data = tuple(int(s) for s in switch_str[1:-1].split(","))
        switch = [1 if i in switch_data else 0 for i in range(length)]
        switches.append(switch)

    return switches

machines = []
with open("input.txt") as f:
    for line in f:
        components = line.strip().split(" ")
        config = [int(n) for n in components[-1][1:-1].split(",")]
        config_length = len(config)
        switches = get_switches(components[1:-1], config_length)
        machines.append((switches, config))

answer = 0
for switches, config in machines:
    A = np.array(switches).transpose()
    c = np.array(config)
    f = np.ones_like(A[0,:], dtype=float)

    constraints = LinearConstraint(A, lb=c, ub=c)
    integrality = np.ones_like(A[0,:])
    bounds = Bounds(0, np.inf)

    res = milp(c=f, constraints=constraints, integrality=integrality, bounds=bounds)
    answer += sum(res.x)

print(answer)