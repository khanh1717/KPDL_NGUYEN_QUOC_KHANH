from itertools import combinations
from collections import Counter, defaultdict
# Vi du minh hoa doc lap: 6 giao dich theo slide luat ket hop, minsup=3.
db=[set(s) for s in ['ABDE','BCE','ABDE','ABCE','ABCDE','BCD']]; minsup=3
def apriori(db):
    items=sorted(set.union(*db)); freq={}; current={(i,) for i in items}; k=1
    while current:
        counts={s:sum(set(s)<=t for t in db) for s in sorted(current)}; level={s for s,n in counts.items() if n>=minsup}; freq.update({s:counts[s] for s in level}); print('C'+str(k),counts,'F'+str(k),sorted(level))
        current={tuple(sorted(set(a)|set(b))) for a,b in combinations(sorted(level),2) if a[:-1]==b[:-1] and all(s in level for s in combinations(sorted(set(a)|set(b)),k))}; k+=1
    return freq
class Node:
    def __init__(self,item,parent=None): self.item=item; self.parent=parent; self.count=0; self.children={}
def fp_tree(paths):
    counts=Counter()
    for path,n in paths:
        for i in path: counts[i]+=n
    order={i:j for j,i in enumerate(sorted((i for i,n in counts.items() if n>=minsup),key=lambda i:(-counts[i],i)))}
    root=Node(None); header=defaultdict(list)
    for path,n in paths:
        node=root
        for i in sorted((i for i in path if i in order),key=order.get):
            if i not in node.children: node.children[i]=Node(i,node); header[i].append(node.children[i])
            node=node.children[i]; node.count+=n
    return header
def mine(paths,prefix=()):
    header=fp_tree(paths); result={}
    for item,nodes in sorted(header.items()):
        new=prefix+(item,); result[tuple(sorted(new))]=sum(n.count for n in nodes); conditional=[]
        for node in nodes:
            p=node.parent; path=[]
            while p.item is not None: path.append(p.item); p=p.parent
            conditional.append((path,node.count))
        result.update(mine(conditional,new))
    return result
a=apriori(db); b=mine([(t,1) for t in db]); print('FP-growth:',sorted(b.items())); assert a==b; print('So khop:',len(a),'tap pho bien')
for s,n in sorted(a.items()):
    for r in range(1,len(s)):
        for left in combinations(s,r):
            conf=n/a[left]
            if conf>=.8: print(left,'->',tuple(i for i in s if i not in left),'conf=',round(conf,3))
