from common import *
rows=[(0,0,0,'+'),(0,0,1,'-'),(0,1,1,'-'),(0,1,1,'-'),(0,0,1,'+'),(1,0,1,'+'),(1,0,1,'-'),(1,0,1,'-'),(1,1,1,'+'),(1,0,1,'+')]
for c in ['+','-']:
    group=[r for r in rows if r[-1]==c]
    print(c,[(sum(r[j]==1 for r in group),len(group)) for j in range(3)])
nb(rows,(0,1,0))
