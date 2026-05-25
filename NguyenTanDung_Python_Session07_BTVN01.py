# Phân tích:
# Chuỗi trong Python có tính bất biến (immutable).
# Các phương thức như .strip(), .title(), .upper(), .lower()
# KHÔNG thay đổi chuỗi gốc mà chỉ TRẢ VỀ một chuỗi mới.
# Nếu không gán lại kết quả vào biến, dữ liệu gốc vẫn giữ nguyên.
#
# Ví dụ lỗi:
#   student_name.strip()   -> kết quả bị bỏ qua, biến không đổi
#   student_name.title()   -> tương tự, không có tác dụng
#
# Cách sửa: gán lại kết quả vào chính biến đó
#   student_name = student_name.strip().title()

# Dữ liệu đầu vào chưa chuẩn hóa
student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email        = "  Student01@GMAIL.COM  "

# Chuẩn hóa: xóa khoảng trắng hai đầu + viết hoa chữ cái đầu mỗi từ
student_name = student_name.strip().title()

# Chuẩn hóa: xóa khoảng trắng hai đầu + viết hoa toàn bộ
student_code = student_code.strip().upper()

# Chuẩn hóa: xóa khoảng trắng hai đầu + viết thường toàn bộ
email = email.strip().lower()

# In kết quả đã chuẩn hóa
print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)