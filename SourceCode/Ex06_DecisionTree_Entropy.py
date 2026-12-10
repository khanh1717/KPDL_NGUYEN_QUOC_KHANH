from common import *
y=[r[-1] for r in TREE_ROWS]; print(f'H(S)={impurity(y):.6f} Gini(S)={impurity(y,"gini"):.6f}')
scores=[show_split([r[j] for r in TREE_ROWS],y,f'a{j+1}') for j in range(2)]
print('Best Gain:',1+int(scores[1][0]>scores[0][0]),'Best Gini:',1+int(scores[1][1]<scores[0][1]))
