a = int(input("nhap a: "))
b = int(input("nhap b: "))
s = a + b
max = 0
while s > 0:
    du = s % 10
    if du > max:
        max = du
    s = s // 10
print("chu so lon nhat la:", max)