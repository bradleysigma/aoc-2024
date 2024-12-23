d, y = {}, 0
for i, j in map(lambda k: k.strip().split("-"), open("input23.txt")):
    d[i], d[j] = d.get(i, set()) | {j}, d.get(j, set()) | {i}
q = {(frozenset([i]), i) for i in d}
while len(q) > 1:
    q = {(frozenset(k|{j}), j) for k,i in q for j in d[i] if j < min(k) and k <= d[j]}
    y += sum(len(k) == 3 and "t" in "".join(k)[::2] for k,i in q)
print(y, ",".join(sorted(min(k for k,i in q))))
