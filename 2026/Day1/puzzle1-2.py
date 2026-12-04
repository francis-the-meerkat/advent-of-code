c = list(map(int, open(0)))
r = sorted(set(c), key=c.count)
print(r[-1]*r[-2]*r[-3], r[0]*r[1]*r[2], sep="\n")
