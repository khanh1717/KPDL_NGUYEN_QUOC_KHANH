from common import *
print('Theo transaction ID:'); association(TX)
print('Theo customer ID (gop hai giao dich, cach hieu thay the):'); association([TX[i]|TX[i+1] for i in range(0,len(TX),2)])
