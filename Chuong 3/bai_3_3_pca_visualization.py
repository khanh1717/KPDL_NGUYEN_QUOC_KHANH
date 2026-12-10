from common import *
print('3.3. PCA Visualization: PC1–PC2')
Z,p,T=pca_data(); fig,axes=plt.subplots(1,2,figsize=(11,4.5))
scatter(axes[0],X,2,3); axes[0].set_title('Selected original features')
scatter(axes[1],T,0,1,['PC1','PC2','PC3','PC4']); axes[1].set_title('PCA: PC1 vs PC2')
print('Kích thước:', T[:,:2].shape, '| Energy:', p.explained_variance_ratio_[:2].sum()*100)
print('Setosa tách khá rõ; Versicolor và Virginica còn giao nhau.')
save(fig,'3_3_pca_visualization')
