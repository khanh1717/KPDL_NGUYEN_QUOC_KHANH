from common import *
y=[r[-1] for r in TREE_ROWS]; print('H(S)=',impurity(y))
a1=show_split([r[0] for r in TREE_ROWS],y,'a1'); a2=show_split([r[1] for r in TREE_ROWS],y,'a2')
vals=sorted(set(r[2] for r in TREE_ROWS)); results=[]
for a,b in zip(vals,vals[1:]):
    t=(a+b)/2; score=show_split([r[2]<=t for r in TREE_ROWS],y,f'a3 <= {t}'); results.append((score[0],t))
print('Best a3 threshold:',max(results)); print('Best overall:',max([(a1[0],'a1'),(a2[0],'a2'),(max(results)[0],'a3')]))
