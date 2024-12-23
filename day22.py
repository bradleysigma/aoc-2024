p, y, = [], []
for i in map(int, open("input22.txt")):
    n, h, p, y = i%10, (None, None, None, None), p+[{}], y+[i]
    for j in range(2000):
        y[-1] ^= y[-1]*64
        y[-1] %= 16777216
        y[-1] ^= y[-1]//32
        y[-1] %= 16777216
        y[-1] ^= y[-1]*2048
        y[-1] %= 16777216
        h, n = h[1:] + ((y[-1]%10) - n,), y[-1]%10
        if h not in p[-1] and None not in h: p[-1][h] = n
z = max(sum(j.get(i, 0) for j in p) for i in set.union(*(set(j) for j in p)))
print(sum(y), z)
