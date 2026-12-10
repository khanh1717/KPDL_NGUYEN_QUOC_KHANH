import numpy as np
# Vi du tu bien soan, khong phai de bai 3.2.1 chua duoc cung cap.
X=np.array([[1,2],[2,4],[3,6]],float)
mu=X.mean(axis=0); A=X-mu; C=A.T@A/(len(X)-1)
val,vec=np.linalg.eigh(C); idx=np.argsort(val)[::-1]; val=val[idx]; vec=vec[:,idx]
if vec[0,0]<0: vec[:,0]*=-1
Z=A@vec[:,:1]; print('X=',X,'mean=',mu,'centered=',A,'cov=',C,'eigenvalues=',val,'PC1=',vec[:,0],'scores=',Z.flatten(),'energy=',val[0]/val.sum(),'reconstruction=',Z@vec[:,:1].T+mu,sep='\n')
