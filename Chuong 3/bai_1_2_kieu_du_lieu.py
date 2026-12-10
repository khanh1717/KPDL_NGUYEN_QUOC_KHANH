from common import *
print('1.2. Data type và Attribute type')
print(df.dtypes)
table(pd.DataFrame({'Thuộc tính': FEATURES+['Species'],
    'Data type': [str(df[c].dtype) for c in FEATURES+['Species']],
    'Attribute type': ['Định lượng liên tục, tỷ lệ']*4+['Định danh (nominal)']}),
    '1_2_kieu_du_lieu', index=False)
print('Nhãn y được mã hóa bằng số nguyên nhưng vẫn là thuộc tính định danh.')
