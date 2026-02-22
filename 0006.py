import time

# 取得時間戳
print("現在時間戳：", time.time())

# 轉成結構化時間
now = time.localtime()
print("現在時間：", now)

# 格式化輸出
print(time.strftime("%Y-%m-%d %H:%M:%S", now))

# 倒數計時
for i in range(5, 0, -1):
    print(i)
    time.sleep(1)
print("時間到！")
