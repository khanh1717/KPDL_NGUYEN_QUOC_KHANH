from common import *
print('4.3. So sánh Original, Min-Max, Z-score')
N=MinMaxScaler().fit_transform(X); Z=StandardScaler().fit_transform(X)
result=pd.concat([stats(A).assign(Data=name) for name,A in [('Original',X),('Min-Max',N),('Z-score',Z)]])
result.index.name='Feature'; table(result.reset_index()[['Data','Feature','Min','Max','Mean','Std']],'4_3_so_sanh',index=False)
print('Min-Max: [0,1]; Z-score: Mean=0, Std=1 (ddof=0). Nhãn và số mẫu không đổi.')
norm_plot([(X,'Original',LABELS),(N,'Min-Max',FEATURES),(Z,'Z-score',FEATURES)],'4_3_so_sanh')
