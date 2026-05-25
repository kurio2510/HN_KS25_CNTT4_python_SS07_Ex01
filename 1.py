# (1) Phân tích lỗi
#  1. Vì sao student_name.strip() không làm thay đổi trực tiếp biến student_name?

#  Trong Python, chuỗi (string) là bất biến (immutable).
#  Các phương thức như strip() không sửa trực tiếp chuỗi cũ, mà tạo ra một chuỗi mới
#  Vì không gán lại kết quả nên giá trị cũ không đổi

#  2. Vì sao student_name.title() không tạo ra "Nguyen Van A"?
#  Tương tự, title() cũng trả về chuỗi mới, nhưng không lưu lại

#  3. Vì sao student_code.upper() không chuyển thành chữ hoa?
#  Vì gọi phương thức nhưng không gán lại biến

# 4. Vì sao email.lower() không có tác dụng?
# Cũng cùng nguyên nhân: chuỗi không bị thay đổi tại chỗ, cần gán lại kết quả

# 5. Muốn các phương thức có hiệu lực cần làm gì?
# Cần gán lại giá trị trả về cho biến
# Hoặc gộp nhiều bước xử lý liên tiếp

# (2) Sửa lỗi – Code đúng chuẩn
student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

student_name = student_name.strip().title()
student_code = student_code.strip().upper()
email = email.strip().lower()

print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)