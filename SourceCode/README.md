# Bài tập kết thúc học phần — Khai phá dữ liệu
Bộ mã nguồn thực hành độc lập, sử dụng dữ liệu và yêu cầu trong đề TS. Nguyễn Thị Ngọc Anh.
## Chạy trên Windows
Giải nén, mở thư mục SourceCode bằng VS Code. Terminal: `python -m pip install -r requirements.txt`.
Chạy từng bài, ví dụ `python Ex01_KNN_1D.py`, hoặc `python run_all.py` để sinh nhật ký từng bài trong `ket_qua`.
Bài bệnh tim: `python HeartDisease_KNN.py` tự tải dữ liệu Cleveland nếu chưa có; nếu mạng không cho phép, tải file processed.cleveland.data ở UCI và đặt vào data. `python HeartDisease_KNN.py --interactive` để nhập 13 thuộc tính. `python run_all.py --heart` chạy cả bài này.
## Quy ước
KNN: khoảng cách Euclid, đồng hạng khoảng cách lấy thứ tự bản ghi, đồng phiếu lấy lớp gần nhất trong nhóm đồng phiếu. Ex2 dùng phân tầng random_state=42; ID của tập kiểm thử in trong log. Ex3 dùng chuẩn hóa fit trên train, cùng train/test cho 2 và 4 thuộc tính. K-means chọn A1,A4,A7 làm tâm ban đầu, cập nhật đến hội tụ. Ex8 luật kết hợp có cả cách đếm theo giao dịch lẫn gộp theo khách hàng vì đề trang 8 không ghi rõ đơn vị; Ex9 bắt buộc theo giao dịch.
PCA_MinhHoa.py là ví dụ tự xây dựng, không phải bản dịch hoặc bài 3.2.1 gốc.
Cây C4.5 minh họa bản rút gọn cho thuộc tính phân loại (gain ratio có lọc gain), không mô phỏng toàn bộ cơ chế pruning, missing values của C4.5 gốc.
Iris đi kèm là bản hiệu chỉnh sklearn (UCI Iris là nguồn gốc). Cleveland UCI: https://archive.ics.uci.edu/dataset/45/heart+disease. Nhãn 0=không bệnh, 1–4 gộp thành 1. Đây là bài thực hành học máy, không phải công cụ chẩn đoán.

## Nguồn dữ liệu Cleveland đi kèm
Nguồn gốc: A. Janosi, W. Steinbrunn, M. Pfisterer, R. Detrano, Heart Disease, UCI Machine Learning Repository, DOI 10.24432/C52P4X (CC BY 4.0). Tải trực tiếp UCI không thành công trong môi trường xử lý, nên sử dụng bản sao công khai https://github.com/Nethranandps/Coronary_heart_disease/blob/main/processed.cleveland.data và đối chiếu từng giá trị chuẩn hóa với bản sao https://github.com/reinaldoq/processing-heart-disease-dataset/blob/master/processed.cleveland.data (303 dòng, 14 cột, 6 ô thiếu, 164/139 lớp). File cục bộ đã được đưa kèm; không cần tải mạng. `BaiTap_ThucHanh.pptx` chứa các bước tính tay và bảng kết quả.
