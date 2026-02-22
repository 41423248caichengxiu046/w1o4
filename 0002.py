#資料區
import os
import time
print(os.getcwd())
os.chdir('C:/Users/user/Desktop/測試區')
print(os.getcwd())
os.makedirs('drinks_data',exist_ok=True)
x=os.listdir('.')
print(x)
t=os.path.join('drinks_data','log.txt')
with open(t,'w',encoding='utf-8') as f:
    f.write('Hello 小綠！這是測試檔案')
os.chdir('C:/Users/user/Desktop/測試區/drinks_data')
x=os.listdir('.')
print(x)
time.sleep(3)
os.rename('log.txt','log_v2.txt')
print('-----')