from common import *
gender=list('MMMMMMFFFFMMMMFFFFFF'); car=['Family','Sports','Sports','Sports','Sports','Sports','Sports','Sports','Sports','Luxury','Family','Family','Family','Luxury','Luxury','Luxury','Luxury','Luxury','Luxury','Luxury']; size=['S','M','M','L','XL','XL','S','S','M','L','L','XL','M','XL','S','S','M','M','M','L']; y=['C0']*10+['C1']*10
print('Overall Gini:',impurity(y,'gini'))
for name,x in [('ID',list(range(1,21))),('Gender',gender),('Car',car),('Size',size)]:
    val,groups=split_score(x,y,'gini'); print(name,{k:dict(Counter(v)) for k,v in groups.items()},f'Gini={val:.6f}')
