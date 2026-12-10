from common import *
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, accuracy_score
ids=np.arange(len(EX2_Y)); tr,te=train_test_split(ids,test_size=.2,random_state=42,stratify=EX2_Y)
tr=np.sort(tr); te=np.sort(te)
print('Train IDs:',tr+1,'Test IDs:',te+1,'Actual:',EX2_Y[te])
for k in range(1,10,2):
    pred=[knn(EX2_X[tr],EX2_Y[tr],q,k) for q in EX2_X[te]]
    cm=confusion_matrix(EX2_Y[te],pred,labels=['+','-'])
    print(f'k={k} pred={pred} matrix={cm.tolist()} acc={accuracy_score(EX2_Y[te],pred):.4f}')
