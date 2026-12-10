from pathlib import Path
from collections import Counter
import numpy as np
import math
ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'ket_qua'
OUT.mkdir(exist_ok=True)
def neighbors(X, y, q):
    d = np.linalg.norm(np.asarray(X, float)-np.asarray(q,float), axis=1)
    ids = np.argsort(np.round(d,12), kind='stable')
    return [(int(i), float(d[i]), y[i]) for i in ids]
def knn(X, y, q, k):
    near = neighbors(X,y,q)[:k]
    votes = Counter(row[2] for row in near)
    # Nếu ngang phiếu, ưu tiên lớp của láng giềng gần nhất trong các lớp đồng hạng.
    return max(votes, key=votes.get)
def impurity(y, kind='entropy'):
    if not len(y): return 0.0
    p=[n/len(y) for n in Counter(y).values()]
    return -sum(v*math.log2(v) for v in p) if kind=='entropy' else 1-sum(v*v for v in p)
def split_score(x, y, kind='entropy'):
    groups={v:[label for a,label in zip(x,y) if a==v] for v in sorted(set(x))}
    return sum(len(g)/len(y)*impurity(g,kind) for g in groups.values()), groups
def show_split(x,y,name):
    h,g=split_score(x,y); gini,_=split_score(x,y,'gini')
    si=impurity(x); gain=impurity(y)-h
    print(name, {k:dict(Counter(v)) for k,v in g.items()},f'H_after={h:.6f} Gain={gain:.6f} Gini={gini:.6f} GainRatio={gain/si if si else 0:.6f}')
    return gain,gini,gain/si if si else 0
def nb(rows,q):
    y=[r[-1] for r in rows]; scores={}
    for c in sorted(set(y)):
        part=[r for r in rows if r[-1]==c]; score=len(part)/len(rows)
        print(f'Lop {c}: prior={len(part)}/{len(rows)}')
        for j,v in enumerate(q):
            count=sum(r[j]==v for r in part); score*=count/len(part)
            print(f' P(X{j+1}={v}|{c})={count}/{len(part)}')
        scores[c]=score
    print('Scores:',scores)
    total=sum(scores.values()); print('Posterior:', {c:v/total for c,v in scores.items()} if total else 'undefined')
    print('Du doan:',max(scores,key=scores.get) if total else 'Can smoothing')
    return scores
EX2_X=np.array([(4,3),(3,7),(7,4),(4,1),(6,5),(5,6),(3,7),(6,2),(4,6),(4,4),(5,8),(7,8),(7,6),(4,10),(9,7),(5,4),(8,5),(6,6),(7,4),(8,8)])
EX2_Y=np.array(['+']*8+['-']*12)
TREE_ROWS=[('T','T',1,'+'),('T','T',6,'+'),('T','F',5,'-'),('F','F',4,'+'),('F','T',7,'-'),('F','T',3,'-'),('F','F',8,'-'),('T','F',7,'+'),('F','T',5,'-')]
TENNIS=[('Sunny','Hot','High',False,'No'),('Sunny','Hot','High',True,'No'),('Overcast','Hot','High',False,'Yes'),('Rainy','Mild','High',False,'Yes'),('Rainy','Cool','Normal',False,'Yes'),('Rainy','Cool','Normal',True,'No'),('Overcast','Cool','Normal',True,'Yes'),('Sunny','Mild','High',False,'No'),('Sunny','Cool','Normal',False,'Yes'),('Rainy','Mild','Normal',False,'Yes'),('Sunny','Mild','Normal',True,'Yes'),('Overcast','Mild','High',True,'Yes'),('Overcast','Hot','Normal',False,'Yes'),('Rainy','Mild','High',True,'No')]
TX=[set(s) for s in ['ade','abce','abde','acde','bce','bde','cd','abc','ade','abe']]
def support(baskets, items): return sum(set(items)<=t for t in baskets)
def association(baskets):
    for items in ['e','bd','bde']:
        n=support(baskets,items); print(f's({items})={n}/{len(baskets)}={n/len(baskets):.4f}')
    for a,b in [('bd','e'),('e','bd')]:
        n=support(baskets,set(a)|set(b)); d=support(baskets,a)
        print(f'conf({a}->{b})={n}/{d}={n/d:.4f}')
