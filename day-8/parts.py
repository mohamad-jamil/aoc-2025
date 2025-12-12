import math

lines = []
with open("input.txt") as f:
    for line in f:
        lines.append(tuple(int(l) for l in line.split(",")))

dists = []
for pt1 in lines:
    for pt2 in lines:
        if pt1 != pt2:
            dists.append((pt1, pt2, math.dist(pt1, pt2)))
        
dists.sort(key=lambda x: x[2])
circuits = []
pts_in_circuit = set()
dists = dists[1::2]

for pt1, pt2, _ in dists:
    if pt1 in pts_in_circuit and pt2 not in pts_in_circuit:
        pts_in_circuit.add(pt2)
        for c in circuits:
            if pt1 in c:
                c.append(pt2)
    elif pt2 in pts_in_circuit and pt1 not in pts_in_circuit:
        pts_in_circuit.add(pt1)
        for c in circuits:
            if pt2 in c:
                c.append(pt1)
    elif pt1 not in pts_in_circuit and pt2 not in pts_in_circuit:
        pts_in_circuit.add(pt1)
        pts_in_circuit.add(pt2)
        circuits.append([pt1, pt2])
    else:
        c1_idx = c2_idx = None

        for i, c in enumerate(circuits):
            if pt1 in c:
                c1_idx = i
            if pt2 in c:
                c2_idx = i

        if c1_idx is not None and c2_idx is not None and c1_idx != c2_idx:
            circuits[c1_idx].extend(circuits[c2_idx])

            seen = set()
            merged = []
            for p in circuits[c1_idx]:
                if p not in seen:
                    seen.add(p)
                    merged.append(p)
            circuits[c1_idx] = merged

            del circuits[c2_idx]

    # NEW CHECK
    if len(circuits) == 1 and len(circuits[0]) == 1000:
        print("DONE")
        print(f"{pt1[0]} * {pt2[0]}")
        print(pt1[0] * pt2[0])
        # print(circuits)
        break

# for dist in dists:
#     print(dist)

# print("========")
# for c in circuits:
#     print(c)

# print([c for subc in circuits for c in subc])
# if circuits == [c for subc in circuits for c in subc]:
#     print("YES THIS IS FLAT")
# circuits.sort(key=len, reverse=True)
# print(len(circuits[0]) * len(circuits[1]) * len(circuits[2]))



# 425, 162, 431, 346
# 805, 906, 739
# 984, 862
# 117, 52
# 941, 819