#資料

import os,time,shutil
print(os.getcwd())#目前所在資料夾
bata=os.path.join('C:/Users/user/Desktop/測試區','drinks_data')#減少出錯和方便
os.chdir(bata)#切換資料夾
print(os.getcwd())
back=os.path.join('C:/Users/user/Desktop/測試區','drinks_backup')
shutil.copytree(bata,back)
os.chdir(back)
print(os.getcwd())
shutil.move('log_v2.txt','drink_log.txt')
桌面=os.path.join('C:/Users/user/Desktop')
print('1')
os.chdir(桌面)
shutil.move(back,桌面)
print('1')