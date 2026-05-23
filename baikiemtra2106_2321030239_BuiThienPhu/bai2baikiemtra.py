n = int(input("nhap n: "))
tong = 0
while n > 0:
    du = n % 10
    tong = tong + du
    n = n // 10
if tong % 3 == 0:
    print("chia het cho 3")
else:
    print("khong chia hêt cho 3")