from common import *
print('2.1. Sáu tổ hợp hai feature')
fig, axes = plt.subplots(3,2,figsize=(10,12))
for ax,(i,j) in zip(axes.flat, PAIRS):
    scatter(ax,X,i,j); ax.set_title(f'{FEATURES[i]} – {FEATURES[j]}')
ranking = pd.DataFrame({'Hạng': range(1,7), 'Cặp': [f'{FEATURES[i]}–{FEATURES[j]}' for i,j in RANK_PAIRS],
    'Nhận xét': ['Setosa tách rõ, hai lớp còn lại ít chồng lấn','PW phân tách tốt, SL hỗ trợ',
    'PW phân tách tốt, SW bổ sung','PL tách Setosa tốt','PL tách Setosa, hai lớp sau giao nhau',
    'Các lớp chồng lấn nhiều']})
table(ranking, '2_1_xep_hang_2d', index=False)
print('Xếp hạng dựa trên quan sát, không phải độ chính xác. Chọn PL và PW.')
save(fig,'2_1_feature_2d')
