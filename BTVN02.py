# Biến tổng điểm ban đầu của khách hàng
total_points = 100

# Hàm cộng điểm thưởng (pure function)
def add_reward_points(current_points, points_earned):
    return current_points + points_earned

# Khách được thưởng 50 điểm
new_total = add_reward_points(total_points, 50)

# In ra kết quả theo yêu cầu (1 dòng)
print(f"Đã cộng thêm 50 điểm. Tổng điểm hiện tại của khách hàng: {new_total}")

# total_points khai báo ở dòng 2 là biến toàn cục (Global) — nó được định nghĩa bên ngoài mọi hàm.
# Vì trong hàm có phép gán total_points = total_points + points_earned, Python coi total_points là biến cục bộ trong hàm; nhưng trước khi gán nó bị tham chiếu nên sinh UnboundLocalError (tham chiếu biến cục bộ chưa được khởi tạo).
# Nếu chỉ đọc (print(total_points)) bên trong hàm thì không bị lỗi — đọc biến toàn cục là hợp lệ khi không có phép gán cùng tên trong hàm.