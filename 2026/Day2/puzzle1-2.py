c = list(map('roygbv'.index, input()))
f = lambda x: sum([(i-p-1)%6+1 for p,i in zip([0, *x], x)])
print(f(c), f(sorted(c, key=lambda x: -x%6)), sep="\n")
