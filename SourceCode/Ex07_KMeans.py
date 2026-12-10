from common import *
import matplotlib.pyplot as plt
X=np.array([(2,10),(2,5),(8,4),(5,8),(7,5),(6,4),(1,2),(4,9)],float)
centers=X[[0,3,6]].copy(); print('Initial centers:',centers.tolist())
for step in range(1,101):
    dist=np.linalg.norm(X[:,None,:]-centers[None,:,:],axis=2); labels=dist.argmin(axis=1)
    new=np.array([X[labels==j].mean(axis=0) if np.any(labels==j) else centers[j] for j in range(3)])
    print(f'Iteration {step}:'); print(np.round(dist,4)); print('clusters:',[[i+1 for i in np.where(labels==j)[0]] for j in range(3)],'centers:',new.tolist())
    if np.allclose(new,centers): break
    centers=new
print('SSE=',sum(np.sum((X[i]-centers[labels[i]])**2) for i in range(len(X))))
fig,ax=plt.subplots(figsize=(7,5));
for j in range(3): ax.scatter(*X[labels==j].T,label=f'C{j+1}',s=75)
for i,(x,y) in enumerate(X): ax.annotate(f'A{i+1}',(x,y),xytext=(5,5),textcoords='offset points')
ax.scatter(*centers.T,marker='X',s=150,c='black',label='Centroid'); ax.set(xlabel='x',ylabel='y',title='K-means: k=3'); ax.grid(alpha=.25); ax.legend(); fig.tight_layout(); fig.savefig(OUT/'kmeans.png',dpi=180); plt.close(fig)
