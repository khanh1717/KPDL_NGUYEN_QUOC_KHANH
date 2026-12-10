from common import *
print('1.1. Cấu trúc bộ dữ liệu Iris')
print('Số mẫu:', X.shape[0], '| Số feature:', X.shape[1], '| Số class:', len(CLASSES))
print('Số giá trị thiếu:', df.isna().sum().sum())
print(df['Species'].value_counts())
table(pd.DataFrame({'Feature': FEATURES, 'English': FULL,
    'Ý nghĩa': ['Chiều dài đài hoa','Chiều rộng đài hoa','Chiều dài cánh hoa','Chiều rộng cánh hoa'],
    'Đơn vị': ['cm']*4}), '1_1_cau_truc', index=False)
print('Nguồn gốc: https://archive.ics.uci.edu/dataset/53/iris')
print('Phiên bản sử dụng: Iris đã hiệu chỉnh của scikit-learn, lưu trong data/iris.csv.')
