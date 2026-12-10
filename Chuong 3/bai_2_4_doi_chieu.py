from common import *
print('2.4. Đối chiếu Visualization và Fisher Score')
B,W,F=fisher(); order=np.argsort(F)[::-1]; R=np.corrcoef(X.T)
result=pd.DataFrame({'Phương pháp':['2D Visualization','3D Visualization','Fisher Score (top 2)'],
    'Feature':['PL, PW','SL, PL, PW',', '.join(FEATURES[i] for i in order[:2])],
    'Tiêu chí':['Mức chồng lấn lớp','Quan sát trong 3 chiều','Tỷ số phân tán giữa/trong lớp']})
table(result,'2_4_doi_chieu',index=False)
print(f'Pearson PL–PW = {R[2,3]:.6f}. Hai feature có thể trùng lặp thông tin.')
print('Kết luận: chọn PL, PW để trực quan hóa, không khẳng định tối ưu với mọi mô hình.')
