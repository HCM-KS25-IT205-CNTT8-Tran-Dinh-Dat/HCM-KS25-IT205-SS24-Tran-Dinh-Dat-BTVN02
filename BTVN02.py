# Hệ thống Thẻ thành viên Rikkei Coffee

class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points = 0

        # Gọi setter để kiểm tra dữ liệu ban đầu
        self.points = points

    # Property chỉ đọc
    @property
    def points(self):
        return self.__points

    # Setter kiểm duyệt dữ liệu
    @points.setter
    def points(self, value):
        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print("Dữ liệu điểm không hợp lệ!")

    # Cộng điểm
    def add_points(self, amount):
        if isinstance(amount, int) and amount > 0:
            self.__points += amount

    # Static Method
    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000


# ==========================
# KỊCH BẢN TEST
# ==========================

card1 = MemberCard("Le Van C", 100)

print("Điểm ban đầu:", card1.points)

# Thu ngân gõ sai
card1.points = -50

print("Điểm sau khi thử gán -50:", card1.points)

# Có thể thử thêm:
# card1.points = "một trăm"

# Gọi trực tiếp từ Class
result = MemberCard.is_eligible_for_voucher(250000)

print(f"\nKhách hàng: {card1.customer_name}")
print(f"Điểm hiện tại: {card1.points}")
print(f"Hóa đơn 250k có được tặng Voucher không? {result}")