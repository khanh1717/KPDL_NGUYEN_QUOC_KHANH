from common import *
print('2.3. Fisher Score = B/W')
B,W,F = fisher(); order=np.argsort(F)[::-1]
result=pd.DataFrame({'Feature':FEATURES,'B':B,'W':W,'Fisher Score':F}).iloc[order].reset_index(drop=True)
result.insert(0,'Hạng',range(1,5)); table(result,'2_3_fisher',index=False)
print('Tính tay PL:')
for c in range(3):
    a=X[y==c,2]; print(CLASSES[c], 'n=',len(a),'mean=',round(a.mean(),6),'variance=',round(a.var(),6))
print(f'B={B[2]:.6f}, W={W[2]:.6f}, F={F[2]:.6f}')
fig,ax=plt.subplots(figsize=(7,4)); bars=ax.bar(result['Feature'],result['Fisher Score'],color='#527b96')
ax.bar_label(bars,fmt='%.4f'); ax.set_ylim(0,max(F)*1.2); ax.set_xlabel('Feature'); ax.set_ylabel('Fisher Score'); ax.set_title('Fisher Score by feature')
save(fig,'2_3_fisher')
