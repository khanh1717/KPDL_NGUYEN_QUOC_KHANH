from common import *
import pandas as pd
import matplotlib.pyplot as plt
from itertools import combinations
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import confusion_matrix,accuracy_score
df=pd.read_csv(ROOT/'data/iris.csv'); y=df.Species.to_numpy(); X=df.iloc[:,:4].to_numpy()
tr,te=train_test_split(np.arange(len(y)),test_size=.2,random_state=42,stratify=y)
fig,axes=plt.subplots(2,3,figsize=(12,7),layout='constrained')
for ax,(i,j) in zip(axes.flat,combinations(range(4),2)):
    for c in sorted(set(y)): ax.scatter(X[y==c,i],X[y==c,j],s=18,label=c,alpha=.8)
    ax.set(xlabel=df.columns[i]+' (cm)',ylabel=df.columns[j]+' (cm)',title=f'{df.columns[i]} - {df.columns[j]}'); ax.legend(fontsize=7)
fig.savefig(OUT/'iris_pairs.png',dpi=160); plt.close(fig)
for cols in [[2,3],[0,1,2,3]]:
    sc=StandardScaler(); a=sc.fit_transform(X[tr][:,cols]); b=sc.transform(X[te][:,cols]); print('Features:',list(df.columns[cols]))
    for k in [1,3,5,7,9]:
        pred=[knn(a,y[tr],q,k) for q in b]; print(f'k={k} accuracy={accuracy_score(y[te],pred):.4f} matrix={confusion_matrix(y[te],pred,labels=sorted(set(y))).tolist()}')
