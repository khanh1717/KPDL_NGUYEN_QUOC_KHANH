import argparse
from urllib.request import urlretrieve
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler,OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.metrics import confusion_matrix,accuracy_score,precision_score,recall_score,f1_score
from common import ROOT,OUT,knn,neighbors
URL='https://archive.ics.uci.edu/ml/machine-learning-databases/heart-disease/processed.cleveland.data'
NAMES='age sex cp trestbps chol fbs restecg thalach exang oldpeak slope ca thal num'.split()
NUM=['age','trestbps','chol','thalach','oldpeak','ca']; CAT=['sex','cp','fbs','restecg','exang','slope','thal']
def main():
    p=argparse.ArgumentParser(description='KNN Cleveland UCI (minh hoa hoc tap, khong dung chan doan lam sang)'); p.add_argument('--data',type=str,default=str(ROOT/'data/processed.cleveland.data')); p.add_argument('--interactive',action='store_true'); args=p.parse_args()
    from pathlib import Path
    path=Path(args.data)
    if not path.exists():
        try: path.parent.mkdir(exist_ok=True,parents=True); urlretrieve(URL,path)
        except Exception as e: raise SystemExit(f'Khong tai duoc Cleveland: {e}. Tai file {URL} va luu tai {path}')
    df=pd.read_csv(path,header=None,names=NAMES,na_values='?'); df=df.apply(pd.to_numeric,errors='coerce'); df=df.dropna(subset=['num']); X=df.drop(columns='num'); y=(df.num>0).astype(int).to_numpy()
    tr,te=train_test_split(np.arange(len(y)),test_size=.2,random_state=42,stratify=y)
    prep=ColumnTransformer([('num',make_pipeline(SimpleImputer(strategy='median'),StandardScaler()),NUM),('cat',make_pipeline(SimpleImputer(strategy='most_frequent'),OneHotEncoder(handle_unknown='ignore',sparse_output=False)),CAT)])
    a=prep.fit_transform(X.iloc[tr]); b=prep.transform(X.iloc[te]); print('Rows:',len(y),'train:',len(tr),'test:',len(te),'classes:',np.bincount(y),'missing:',X.isna().sum().to_dict())
    stats=[]
    for k in [1,3,5,7,9]:
        pred=[knn(a,y[tr],q,k) for q in b]; cm=confusion_matrix(y[te],pred,labels=[0,1]); tn,fp,fn,tp=cm.ravel(); vals=[accuracy_score(y[te],pred),precision_score(y[te],pred,zero_division=0),recall_score(y[te],pred,zero_division=0),f1_score(y[te],pred,zero_division=0)]; stats.append([k,tn,fp,fn,tp,*vals]); print(k,cm.tolist(),vals)
    pd.DataFrame(stats,columns=['k','TN','FP','FN','TP','Accuracy','Precision','Recall','F1']).to_csv(OUT/'heart_metrics.csv',index=False)
    print('Sample held out:',X.iloc[te[0]].to_dict(),'pred=',knn(a,y[tr],b[0],5),'actual=',y[te[0]],'neighbors=',neighbors(a,y[tr],b[0])[:5])
    fig,ax=plt.subplots();
    for c in [0,1]: ax.scatter(X.loc[y==c,'age'],X.loc[y==c,'thalach'],label=str(c),alpha=.6)
    ax.set(xlabel='Age (years)',ylabel='Maximum heart rate (bpm)',title='Cleveland Heart Disease'); ax.legend(title='Label'); fig.tight_layout(); fig.savefig(OUT/'heart_scatter.png',dpi=160); plt.close(fig)
    if args.interactive:
        q={name:float(input(name+': ')) for name in NAMES[:-1]}; print('Nhan du doan:',knn(a,y[tr],prep.transform(pd.DataFrame([q]))[0],5),'(chi la minh hoa hoc tap)')
if __name__=='__main__': main()
