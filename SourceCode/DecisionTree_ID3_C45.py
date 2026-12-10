from common import *
import json
# Minh hoa cay phan lop cho thuoc tinh phan loai; C4.5 dung gain ratio va loc gain.
def tree(rows, features, mode):
    y=[r[-1] for r in rows]; counts=Counter(y); majority=counts.most_common(1)[0][0]
    if len(counts)==1 or not features: return majority
    scores=[]
    for j in features:
        x=[r[j] for r in rows]; after,_=split_score(x,y); gain=impurity(y)-after; si=impurity(x)
        scores.append((j,gain,gain/si if si else 0))
    if mode=='ID3': best=max(scores,key=lambda z:z[1])
    else:
        avg=sum(z[1] for z in scores)/len(scores); best=max((z for z in scores if z[1]>=avg-1e-12),key=lambda z:z[2])
    j,gain,_=best
    if gain<=1e-12: return majority
    return {'feature':['Outlook','Temp','Humidity','Windy'][j],'default':majority,'children':{str(v):tree([r for r in rows if r[j]==v],[i for i in features if i!=j],mode) for v in sorted(set(r[j] for r in rows))}}
for mode in ['ID3','C4.5']:
    print(mode,json.dumps(tree(TENNIS,list(range(4)),mode),indent=2))
