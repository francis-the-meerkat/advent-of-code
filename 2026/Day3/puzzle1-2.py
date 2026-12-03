c = [(n,m) for n,row in enumerate(open(0).read().splitlines()) for m,cell in enumerate(row) if cell == "#"]
call = set(c)
s1=s2=0

for num, (row1, cell1) in enumerate(c):
    for (row2, cell2) in c[num+1:]:
        drow, dcell = row2-row1, cell2-cell1
        if (row1,cell2) in call and(row2, cell1) in call and drow==dcell:
            s1 += 1
        for rrow, rcell in (-dcell, drow), (dcell, -drow):
            if (row1+rrow, cell1+rcell) in call and (row2+rrow, cell2+rcell) in call:
                s2 += 1

print(s1, s2//4, sep="\n")
