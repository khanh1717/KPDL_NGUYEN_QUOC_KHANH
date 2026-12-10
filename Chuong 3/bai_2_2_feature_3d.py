from common import *
print('2.2. Bốn tổ hợp ba feature')
fig = plt.figure(figsize=(11,10))
for pos,(i,j,k) in enumerate(TRIPLES,1):
    ax=fig.add_subplot(2,2,pos,projection='3d')
    scatter(ax,X,i,j,LABELS,k); ax.set_title(' – '.join(FEATURES[t] for t in (i,j,k)))
table(pd.DataFrame({'Tổ hợp': ['–'.join(FEATURES[t] for t in q) for q in TRIPLES],
    'Nhận xét': ['Có PL; hai lớp sau còn chồng lấn','Có PW, cải thiện góc nhìn',
    'Giữ hai feature cánh hoa và SL','Giữ hai feature cánh hoa và SW']}), '2_2_nhan_xet', index=False)
print('Đề xuất SL–PL–PW nếu cần 3 chiều; 2D PL–PW dễ quan sát hơn.')
save(fig,'2_2_feature_3d')
