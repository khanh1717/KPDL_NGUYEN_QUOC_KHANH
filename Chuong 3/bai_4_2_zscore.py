from common import *
print('4.2. Z-score Standardization')
Z=StandardScaler().fit_transform(X); manual=(X-X.mean(0))/X.std(0,ddof=0)
table(pd.DataFrame({'Mean trước':X.mean(0),'Std trước':X.std(0),'Mean sau':Z.mean(0),'Std sau':Z.std(0)},index=FEATURES),'4_2_zscore')
for j in (2,3): print(f'{FEATURES[j]} mẫu 1: ({X[0,j]} - {X.mean(0)[j]:.6f}) / {X.std(0)[j]:.6f} = {manual[0,j]:.6f}')
print('Khớp sklearn:',np.allclose(Z,manual)); print('Giá trị âm nghĩa là nhỏ hơn trung bình.')
pd.DataFrame(Z,columns=FEATURES).assign(Species=df['Species']).to_csv(OUT/'4_2_data_zscore.csv',index=False)
norm_plot([(X,'Original',LABELS),(Z,'Z-score',FEATURES)],'4_2_zscore')
