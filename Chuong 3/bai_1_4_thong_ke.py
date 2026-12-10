from common import *
print('1.4. Min, Max, Mean, Standard Deviation (ddof=0)')
s = stats(X); s['Range'] = s['Max'] - s['Min']; table(s, '1_4_thong_ke')
a = X[:,0]; n = len(a)
mean = a.sum()/n; std = np.sqrt((a**2).sum()/n-mean**2)
print(f'Tính tay SL: sum={a.sum():.1f}, sum(x²)={(a**2).sum():.2f}, n={n}')
print(f'Mean={mean:.6f}; Std={std:.6f}; khớp NumPy:', np.isclose(std,s.loc['SL','Std']))
