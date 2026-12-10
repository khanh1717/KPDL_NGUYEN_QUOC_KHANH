from common import *
print('4.1. Min-Max Normalization')
N=MinMaxScaler().fit_transform(X); manual=(X-X.min(0))/(X.max(0)-X.min(0))
table(pd.DataFrame({'Min trước':X.min(0),'Max trước':X.max(0),'Min sau':N.min(0),'Max sau':N.max(0)},index=FEATURES),'4_1_minmax')
print('PL mẫu 1: (1.4-1.0)/(6.9-1.0) =',manual[0,2]); print('PW mẫu 1: (0.2-0.1)/(2.5-0.1) =',manual[0,3]); print('Khớp sklearn:',np.allclose(manual,N))
pd.DataFrame(N,columns=FEATURES).assign(Species=df['Species']).to_csv(OUT/'4_1_data_minmax.csv',index=False)
norm_plot([(X,'Original',LABELS),(N,'Min-Max',FEATURES)],'4_1_minmax')
