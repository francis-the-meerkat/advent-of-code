c = open(0).read().splitlines()
seq = lambda s: next(size for size in range(1,len(s)+1) if all(len({ch for ch in s[j::size] if ch != "?"}) <= 1 for j in range(size))) 
print(sum(seq(i) for i in c), seq(''.join(c)), sep="\n")
