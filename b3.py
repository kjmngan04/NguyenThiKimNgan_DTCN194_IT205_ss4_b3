receipt = []
total_receipt = int(input("Nhập vào số lượng hóa đơn trong ca:"))
max = None
min = None
for i in range(total_receipt):
    receipt_value = float(input(f"Nhập vào giá trị hóa đơn thứ {i+1}:"))
    if max is None or receipt_value > max:
        max = receipt_value
    if min is None or receipt_value < min:
        min = receipt_value
print(f"hóa đơn có giá trị cao nhất là {max}")
print(f"hóa đơn có giá trị thấp nhất là {min}")