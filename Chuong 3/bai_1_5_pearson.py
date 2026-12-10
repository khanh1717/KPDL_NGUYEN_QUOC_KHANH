from common import *
print('1.5. Pearson correlation')
R = np.corrcoef(X.T); table(pd.DataFrame(R,index=FEATURES,columns=FEATURES), '1_5_pearson')
a,b = X[:,2], X[:,3]; da,db = a-a.mean(), b-b.mean()
num = np.sum(da*db); den = np.sqrt(np.sum(da**2)*np.sum(db**2))
print(f'PL–PW: tử số={num:.6f}, mẫu số={den:.6f}, r={num/den:.6f}')
fig, axes = plt.subplots(3,2,figsize=(10,12))
for ax,(i,j) in zip(axes.flat, PAIRS):
    scatter(ax,X,i,j); ax.set_title(f'{FEATURES[i]} – {FEATURES[j]} | r={R[i,j]:.4f}')
print('PL và PW tương quan dương rất mạnh; có khả năng trùng lặp thông tin.')
save(fig,'1_5_pearson_scatter')
