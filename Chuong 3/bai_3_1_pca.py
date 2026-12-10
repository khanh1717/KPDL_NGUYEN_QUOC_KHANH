from common import *
print('3.1. PCA sau Z-score')
Z,p,T=pca_data(); labels=[f'PC{i}' for i in range(1,5)]
table(pd.DataFrame(np.cov(Z.T), index=FEATURES,columns=FEATURES),'3_1_covariance')
result=pd.DataFrame(p.components_,index=labels,columns=FEATURES)
result['Eigenvalue']=p.explained_variance_; result['Variance ratio']=p.explained_variance_ratio_
result['Cumulative']=p.explained_variance_ratio_.cumsum(); table(result,'3_1_pca')
print('Mẫu 1 sau chuẩn hóa:', Z[0]); print('Tính PC1 thủ công:',(Z[0]-p.mean_) @ p.components_[0]); print('PC1 từ transform:',T[0,0])
print('Lưu ý: dấu vector riêng có thể đảo giữa các phiên bản thư viện.')
pd.DataFrame(T,columns=labels).assign(Species=df['Species']).to_csv(OUT/'3_1_pca_scores.csv',index=False)
