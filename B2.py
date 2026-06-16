"""
Phân tích lỗi:

1. Nếu để thuộc tính points ở dạng public, người dùng có thể gán các giá trị không hợp lệ như số âm hoặc chuỗi ký tự. Điều này làm sai lệch dữ liệu trong hệ thống và có thể gây lỗi cho các phép toán cộng/trừ điểm về sau.

2. Để tạo bộ lọc kiểm tra dữ liệu trước khi cho phép gán giá trị mới cho __points, cần sử dụng Decorator @property kết hợp với @points.setter.

3. Trong hàm is_eligible_for_voucher, tham số self là dư thừa vì hàm không sử dụng bất kỳ thuộc tính hay phương thức nào của đối tượng. Điều này làm thiết kế kém hợp lý và bắt buộc phải tạo object mới có thể gọi hàm.

4. Để gọi trực tiếp bằng MemberCard.is_eligible_for_voucher(250000) mà không cần tạo object, cần sử dụng Decorator @staticmethod.

5. Khác biệt giữa @staticmethod và @classmethod:
   - @staticmethod: Không nhận self hoặc cls, hoạt động như hàm tiện ích độc lập bên trong class.
   - @classmethod: Nhận tham số cls và có thể truy cập hoặc thay đổi thuộc tính của lớp.
"""


# Hệ thống Thẻ thành viên Rikkei Coffee

class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points = 0
        self.points = points

    @property
    def points(self):
        return self.__points

    @points.setter
    def points(self, value):
        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print("Dữ liệu điểm không hợp lệ!")

    def add_points(self, amount):
        if isinstance(amount, int) and amount > 0:
            self.__points += amount

    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000


# --- KỊCH BẢN KIỂM THỬ ---

card1 = MemberCard("Le Van C", 100)

# Thử gán dữ liệu sai
card1.points = -50

# card1.points = "một trăm"

# Gọi trực tiếp từ Class
result = MemberCard.is_eligible_for_voucher(250000)

print(f"Khách hàng: {card1.customer_name} | Điểm hiện tại: {card1.points}")
print(f"Hóa đơn 250k có được tặng Voucher không? {result}")