from pathlib import Path
import subprocess,sys,os
root=Path(__file__).resolve().parent; out=root/'ket_qua'; out.mkdir(exist_ok=True)
files=sorted(root.glob('Ex*.py'))+[root/'DecisionTree_ID3_C45.py',root/'Apriori_FPGrowth.py',root/'PCA_MinhHoa.py']
if '--heart' in sys.argv: files.append(root/'HeartDisease_KNN.py')
for f in files:
    print(f.name,flush=True)
    r=subprocess.run([sys.executable,str(f)],capture_output=True,text=True,encoding='utf-8',env={**os.environ,'MPLBACKEND':'Agg','PYTHONUTF8':'1'},cwd=root)
    (out/(f.stem+'.txt')).write_text(r.stdout+r.stderr,encoding='utf-8'); print('OK' if r.returncode==0 else 'FAIL')
    if r.returncode: print(r.stderr); sys.exit(r.returncode)
