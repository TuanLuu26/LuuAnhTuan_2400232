while True:
    try:
        n = int(input("Nhap vao so nguyen duong N: "))
        if n > 0:
            break
        else:
            print("N phai la so nguyen duong (> 0). Vui long nhap lai!")
    except ValueError:
        print("Gia tri khong hop le. Vui long nhap lai so nguyen duong!")

tong = sum(range(1, n + 1))
print(f"Tong tu 1 den {n} la: {tong}")

if tong % 2 == 0:
    print(f"Tong {tong} la so chan")
else:
    print(f"Tong {tong} la so le")
