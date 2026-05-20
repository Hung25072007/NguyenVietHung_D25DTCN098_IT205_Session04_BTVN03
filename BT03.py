amount = int(input("Nhập số lượng hoá đơn trong ca: "))

maxvalue = -999999999999
minvalue = 999999999999

for i in range(1, amount + 1):
    cost = int(input(f"Nhập giá trị hóa đơn thứ {i}: "))

    if minvalue > cost:
        minvalue = cost

    if maxvalue < cost:
        maxvalue = cost

print("--- KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE ---")
print(f"Hóa đơn có giá trị cao nhất: {maxvalue} VND")
print(f"Hóa đơn có giá trị thấp nhất: {minvalue} VND")