from common import *
X=np.array([0.5,3,4.5,4.6,4.9,5.2,5.3,5.5,7,9.5]).reshape(-1,1)
y=np.array(list('--+++--+--'))
q=[5.0]
for i,d,c in neighbors(X,y,q): print(f'{i+1:2} x={X[i,0]:.1f} d={d:.1f} class={c}')
for k in [1,3,5,9]:
    near=neighbors(X,y,q)[:k]; print(f'k={k} votes={dict(Counter(r[2] for r in near))} -> {knn(X,y,q,k)}')
