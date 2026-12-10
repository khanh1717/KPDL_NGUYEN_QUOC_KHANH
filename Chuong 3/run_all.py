"""Chạy lần lượt 16 bài, lưu bảng và ảnh; không bật cửa sổ biểu đồ."""
import os
import subprocess
import sys
from pathlib import Path
root=Path(__file__).resolve().parent
env=dict(os.environ,IRIS_NO_SHOW='1',PYTHONIOENCODING='utf-8')
# Giới hạn số luồng để tránh chi phí khởi động lớn với dữ liệu nhỏ.
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    env[key]='1'
files=sorted(root.glob('bai_*.py'))
out=root/'ket_qua'; out.mkdir(exist_ok=True)
failed=[]
with (out/'tong_hop_ket_qua.txt').open('w',encoding='utf-8') as log:
    for file in files:
        print(f'Đang chạy {file.name}',flush=True)
        r=subprocess.run([sys.executable,str(file)],cwd=root,env=env,capture_output=True,encoding='utf-8',errors='replace')
        log.write(f'\n=== {file.name} ===\n{r.stdout}{r.stderr}\n')
        print('OK' if r.returncode==0 else 'LỖI',flush=True)
        if r.returncode: failed.append(file.name)
print(f'Hoàn thành: {len(files)-len(failed)}/{len(files)}. Xem thư mục ket_qua.')
if failed:
    print('Các file lỗi:',failed); sys.exit(1)
