from common import *
print('3.4. Feature Selection vs Feature Extraction')
Z,p,T=pca_data(); selected=X[:,[2,3]]; extracted=T[:,:2]
print('Selection:',X.shape,'->',selected.shape,'| Extraction:',X.shape,'->',extracted.shape)
table(pd.DataFrame({'Tiêu chí':['Quá trình','Đầu ra','Nhãn','Diễn giải'],
    'Selection':['4 -> 2: chọn PL, PW','Cột gốc (cm)','Fisher dùng nhãn','Dễ hiểu'],
    'Extraction':['4 -> 2: chuẩn hóa rồi PCA','PC1, PC2','PCA không dùng nhãn','Tổ hợp tuyến tính']}),'3_4_so_sanh',index=False)
print(f'PCA giữ {p.explained_variance_ratio_[:2].sum()*100:.4f}% phương sai chuẩn hóa.')
norm_plot([(X,'Feature Selection: PL–PW',LABELS), (T[:,[2,3,0,1]],'Feature Extraction: PC1–PC2',['PC3','PC4','PC1','PC2'])], '3_4_so_sanh')
