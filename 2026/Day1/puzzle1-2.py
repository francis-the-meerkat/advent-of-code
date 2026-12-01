c,d,r = list(map(int, open(0).read().splitlines())), {}, 0
for i in set(c):
    d[i] = c.count(i)
r = sorted(d, key=lambda i: d[i])

print(r[-1]*r[-2]*r[-3], r[0]*r[1]*r[2], sep="\n")
