import random
m=random.randint(1,99)
a=0
z=100
k=0
print(a)
while True:
    print('1')
    s=(a,'~',z)
    print(s)
    x=input("猜數字",s)
    print('1')
    q=int(x)
    print('1')
    k+=1
    if q==m:
        print('恭喜你答對了!!!')
        print('一共花了',k,'次')
    elif q<m:
        a=q
    elif q>m:
        z=q