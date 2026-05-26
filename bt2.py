# code đề bài
"""# Danh sách đơn hàng ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
express_orders.append("GE104")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
express_orders.insert(0, "GE100-FAST")

# Sửa mã đơn hàng bị nhập sai
express_orders[1] = "GE102-UPDATED"

# Xóa đơn hàng bị khách hủy
express_orders.pop(3)

# Lấy đơn hàng đầu tiên ra để bắt đầu giao
current_order = express_orders.pop()

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order) 
"""
""" 
express_orders.insert(0, "GE100-FAST")
Vì insert(0, value) sẽ chèn phần tử vào đầu danh sách và đẩy các phần tử cũ sang phải 1 vị trí.

express_orders[1] = "GE102-UPDATED"
Sau khi chèn "GE100-FAST" vào đầu danh sách thì "GE102-WRONG" nằm ở index = 2

express_orders.pop(3)
Có vẻ đúng, nhưng cách dùng này phụ thuộc vào vị trí index.
Trong bài toán nghiệp vụ, nên dùng:
remove(value) để xóa đúng mã đơn hàng theo giá trị.

Phương thức pop() không truyền index sẽ lấy phần tử cuối ở list

Do pop() không truyền index nên lấy phần tử cuối cùng nên index lấy là "GE104"

Muốn lấy đơn hàng đầu tiên ra để giao cần viết:
current_order = express_orders.pop(0) 
"""

# code sửa
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

express_orders.append("GE104")

express_orders.insert(0, "GE100-FAST")

express_orders[2] = "GE102-UPDATED"

express_orders.remove("GE103-CANCEL")

current_order = express_orders.pop(0)

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)