customer_name = input("Nhap ten khach hang: ")
product_name = input("Nhap ten san pham: ")
unit_price = int(input("Nhap don gia san pham: "))
quantity = int(input("Nhap so luong mua: "))
total_amount = unit_price * quantity
discounted_amount = total_amount
if total_amount >= 100000:
    discounted_amount = total_amount * 0.9

print("\n---hoa don hang mua---")
print(f"Khach hang: {customer_name}")
print(f"San pham: {product_name}")
print(f"Don gia: {unit_price} VND")
print(f"So luong: {quantity}")
print(f"Thanh tien: {total_amount} VND")

if total_amount >= 100000:
    print("Giam gia: 10%")
    print(f"So tien sau giam gia: {discounted_amount:.0f} VND")

print("-" * 10)
