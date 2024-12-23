from functools import cache

p = {"7": 0+0j, "8": 1+0j, "9": 2+0j,
     "4": 0+1j, "5": 1+1j, "6": 2+1j,
     "1": 0+2j, "2": 1+2j, "3": 2+2j,
                "0": 1+3j, "A": 2+3j}
q = {           "^": 1+0j, "A": 2+0j,
     "<": 0+1j, "v": 1+1j, ">": 2+1j}

@cache
def f(x, t, r, b=False):
    n, u, s = 2**60, [(x, "")], lambda m: m and int(abs(m) / m)
    for x, v in u:
        n = min(n, sum(f(q[k], q[j], r-1) for j, k in zip(v+"A", "A"+v)) if r else len(v+"A")) if x == t else n
        if x == t or x not in (p if b else q).values(): continue
        u += [(x+s((t-x).real), v + " ><"[s((t-x).real)])] if (t-x).real else []
        u += [(x+1j*s((t-x).imag), v + " v^"[s((t-x).imag)])] if (t-x).imag else []
    return n

d, y, z = map(str.strip, open("input21.txt")), [], []
for i in d:
    x, y, z = p["A"], y+[0], z+[0]
    for j in map(p.get, i):
        x, y[-1], z[-1] = j, y[-1]+f(x, j, 2, True), z[-1]+f(x, j, 25, True)
    y[-1], z[-1] = y[-1]*int(i.replace("A", "")), z[-1]*int(i.replace("A", ""))
print(sum(y), sum(z))
assert sum(y) == 211930
assert sum(z) == 263492840501566
