try:
    import os, csv, chardet

    # === 檔案路徑設定 ===
    名 = os.path.join('C:/Users/user/Desktop/測試區/名單.csv')
    出 = os.path.join('C:/Users/user/Desktop/測試區/出席名單.csv')

    # === 自動偵測編碼 ===
    def detect_encoding(filepath):
        with open(filepath, 'rb') as f:
            raw = f.read(2048)
        result = chardet.detect(raw)
        return result['encoding']

    # === 讀取名單函式 ===
    def 讀取名單(路徑):
        編碼 = detect_encoding(路徑)
        print(f"📄 讀取 {os.path.basename(路徑)} (偵測編碼: {編碼})")

        with open(路徑, 'r', encoding=編碼, newline='') as f:
            # 偵測是 Tab 還是逗號分隔
            sample = f.readline()
            f.seek(0)
            分隔符 = '\t' if '\t' in sample else ','
            reader = csv.DictReader(f, fieldnames=['學號', '姓名'], delimiter=分隔符)
            名單 = []
            for row in reader:
                if row['學號'] != '學號':  # 跳過標題列
                    名單.append({'學號': row['學號'].strip(), '姓名': row['姓名'].strip()})
            return 名單

    # === 讀取兩份名單 ===
    所有 = 讀取名單(名)
    出席 = 讀取名單(出)

    # === 建立比對 ===
    所有學號 = {x['學號']: x['姓名'] for x in 所有}
    出席學號 = {x['學號']: x['姓名'] for x in 出席}

    缺席 = []
    for sid, name in 所有學號.items():
        if sid not in 出席學號:
            缺席.append({'學號': sid, '姓名': name})

    # === 輸出結果 ===
    print("\n✅ 出席名單：")
    for s in 出席:
        print(f"  {s['學號']} {s['姓名']}")

    print("\n❌ 缺席名單：")
    if 缺席:
        for s in 缺席:
            print(f"  {s['學號']} {s['姓名']}")
    else:
        print("  全員到齊！")







except ValueError as a:
    print('錯誤-類別:轉型錯誤，例如 int("abc")',a)
except TypeError:
    print('錯誤-類別:類型錯誤，例如數字加字串：1 + "2"')
except ZeroDivisionError:
    print('錯誤-類別:除以零')
except IndexError:
    print('錯誤-類別:索引超出範圍')
except KeyError:
    print('錯誤-類別:找不到鍵')
except FileNotFoundError:
    print('錯誤-類別:找不到檔案')
except PermissionError: 
    print('錯誤-類別:沒有權限打開檔案')
except ImportError:
    print('錯誤-類別:模組載入失敗')
except AttributeError:
    print('錯誤-類別:沒有這個屬性或方法')
except NameError:
    print('錯誤-類別:使用未定義的變數')
except Exception as a:
    print('錯誤-類別:其他',a)