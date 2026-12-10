from common import *
for j,name in enumerate(['Outlook','Temp','Humidity','Windy']):
    print(name,{v:{c:sum(r[j]==v and r[-1]==c for r in TENNIS) for c in ['Yes','No']} for v in sorted(set(r[j] for r in TENNIS))})
nb(TENNIS,('Sunny','Cool','High',True))
