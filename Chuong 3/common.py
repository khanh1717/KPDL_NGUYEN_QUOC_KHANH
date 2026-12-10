"""Hàm dùng chung; không cần chạy file này trực tiếp."""
import os
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
if os.getenv('IRIS_NO_SHOW') == '1':
    matplotlib.use('Agg')
import matplotlib.pyplot as plt
from itertools import combinations
from sklearn.preprocessing import MinMaxScaler, StandardScaler
from sklearn.decomposition import PCA

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'ket_qua'
OUT.mkdir(exist_ok=True)
FEATURES = ['SL', 'SW', 'PL', 'PW']
FULL = ['Sepal length', 'Sepal width', 'Petal length', 'Petal width']
CLASSES = ['setosa', 'versicolor', 'virginica']
COLORS = ['#277da1', '#d18b29', '#50864f']
MARKERS = ['o', '^', 's']
PAIRS = list(combinations(range(4), 2))
TRIPLES = list(combinations(range(4), 3))
RANK_PAIRS = [(2,3), (0,3), (1,3), (0,2), (1,2), (0,1)]
LABELS = [f'{x} (cm)' for x in FEATURES]
df = pd.read_csv(ROOT / 'data' / 'iris.csv')
X = df[FEATURES].to_numpy(dtype=float)
y = df['Species'].map(dict(zip(CLASSES, range(3)))).to_numpy(dtype=int)
np.set_printoptions(precision=4, suppress=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10})

def stats(A):
    return pd.DataFrame({'Min': A.min(0), 'Max': A.max(0),
                         'Mean': A.mean(0), 'Std': A.std(0, ddof=0)}, index=FEATURES)

def table(frame, name, index=True):
    print(frame.to_string(index=index, float_format=lambda x: f'{x:.6f}'))
    frame.to_csv(OUT / f'{name}.csv', index=index, encoding='utf-8-sig')

def scatter(ax, A, i, j, labels=LABELS, k=None):
    for c, label in enumerate(CLASSES):
        mask = y == c
        values = [A[mask,i], A[mask,j]]
        if k is not None:
            values.append(A[mask,k])
        ax.scatter(*values, color=COLORS[c], marker=MARKERS[c],
                   label=label.capitalize(), s=19, alpha=0.75)
    ax.set_xlabel(labels[i]); ax.set_ylabel(labels[j])
    if k is not None:
        ax.set_zlabel(labels[k]); ax.view_init(elev=22, azim=-60)
    else:
        ax.grid(alpha=0.2)
    ax.legend(fontsize=8, loc='best')

def save(fig, name):
    fig.tight_layout()
    path = OUT / f'{name}.png'
    fig.savefig(path, dpi=180, bbox_inches='tight')
    print(f'Đã lưu: {path.name}')
    if os.getenv('IRIS_NO_SHOW') != '1':
        plt.show()
    plt.close(fig)

def fisher():
    mean = X.mean(axis=0)
    B = np.zeros(4); W = np.zeros(4)
    for c in range(3):
        group = X[y == c]
        B += len(group) * (group.mean(axis=0) - mean)**2
        W += len(group) * group.var(axis=0, ddof=0)
    return B, W, B/W

def pca_data():
    Z = StandardScaler().fit_transform(X)
    model = PCA(n_components=4, svd_solver='full').fit(Z)
    T = model.transform(Z)
    return Z, model, T

def norm_plot(items, name):
    fig, axes = plt.subplots(1, len(items), figsize=(5*len(items), 4.5))
    for ax, (A, title, labels) in zip(axes, items):
        scatter(ax, A, 2, 3, labels)
        ax.set_title(title)
    save(fig, name)
