m = int(input("nhap m: "))
n = int(input("nhap n: "))
tong = 0
while n > 0:
    du = n % 10
    tong = tong + du
    n = n // 10
if m % tong == 0:
    print("chia het")
else:
    print("khong chia het")