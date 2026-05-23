n = int(input("nhap so luong phan tu: "))
tong = 0
dem = 0
i = 0
while i < n:
    x = float(input("nhap so: "))
    if x > 0 and x < 1000:
        tong = tong + x
        dem = dem + 1
    i = i + 1
if dem > 0:
    print("trung binh cong:", tong / dem)
else:
    print("khong co so hop le")