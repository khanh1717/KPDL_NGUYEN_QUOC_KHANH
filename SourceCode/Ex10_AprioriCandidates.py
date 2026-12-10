from itertools import combinations
F3={tuple(map(int,s)) for s in ['123','124','125','134','135','234','235','345']}
c1={tuple(sorted(set(a)|{b})) for a in F3 for b in range(1,6) if b not in a}
c2={tuple(sorted(set(a)|set(b))) for a,b in combinations(sorted(F3),2) if a[:2]==b[:2]}
keep={c for c in c2 if all(s in F3 for s in combinations(c,3))}
print('F3 x F1:',sorted(c1)); print('Apriori join:',sorted(c2)); print('After prune:',sorted(keep))
for c in sorted(c2-keep): print('Removed:',c,'missing:',[s for s in combinations(c,3) if s not in F3])
