n = int(input("nhap n: "))
tich = 1
while n > 0:
    du = n % 10
    tich = tich * du
    n = n // 10
if tich % 2 == 0 and tich > 20:
    print("thoa man")
else:
    print("khong thoa man")