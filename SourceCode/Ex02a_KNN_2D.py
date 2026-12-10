from common import *
q=[7,5]
for i,d,c in neighbors(EX2_X,EX2_Y,q): print(f'{i+1:2} {EX2_X[i]} d={d:.4f} class={c}')
for k in [1,3,5,9]:
    print(f'k={k} votes={dict(Counter(r[2] for r in neighbors(EX2_X,EX2_Y,q)[:k]))} -> {knn(EX2_X,EX2_Y,q,k)}')
