from common import *
print('1.3. Ma trận X và vector y')
print('X.shape =', X.shape, '| y.shape =', y.shape)
print('Mã lớp:', dict(enumerate(CLASSES)))
print('Record đầu tiên (x,y):', (X[0].tolist(), int(y[0])))
training = df[FEATURES].copy(); training.insert(0, 'Sample', np.arange(1,len(X)+1))
training['y'] = y; training['Species'] = df['Species']
print(training.head(5).to_string(index=False))
training.to_csv(OUT/'1_3_training_set.csv', index=False, encoding='utf-8-sig')
np.savetxt(OUT/'1_3_X.csv', X, delimiter=',', fmt='%.1f')
np.savetxt(OUT/'1_3_y.csv', y, delimiter=',', fmt='%d')
