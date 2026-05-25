student_name = " nguyEn vAn a "
student_code = " rk-001-python "
email = " Student01@GMAIL.COM "

new_student_name = student_name.strip().title()

new_student_code = student_code.strip().upper()

new_email = email.strip().lower()

print("Họ tên:", new_student_name)
print("Mã học viên:", new_student_code)
print("Email:", new_email)





# Phân tích lỗi

# Vì sao student_name.strip() không làm thay đổi trực tiếp biến student_name?
# Vì các phương thức xử lý chuỗi trong Python (string methods) như strip(), title(), upper(), lower()... không thay đổi chuỗi gốc. Chúng trả về một chuỗi mới sau khi xử lý.
# Nếu không gán lại giá trị cho biến, chuỗi gốc vẫn giữ nguyên.

# Vì sao student_name.title() không tạo ra kết quả "Nguyen Van A"?
# Cũng vì lý do trên: student_name.title() tạo ra chuỗi mới nhưng không gán lại vào biến student_name.
# Biến student_name vẫn chứa giá trị cũ " nguyEn vAn a ".

# Vì sao student_code.upper() không làm mã học viên chuyển thành chữ hoa?
# Tương tự, upper() trả về chuỗi mới nhưng không được gán lại cho student_code.

# Vì sao email.lower() không làm email chuyển thành chữ thường?
# Lý do giống hệt: lower() không thay đổi trực tiếp biến email.

# Muốn các phương thức xử lý chuỗi có hiệu lực, cần làm gì?
# Phải gán lại kết quả vào biến. Ví dụ:Pythonstudent_name = student_name.strip().title()
# student_code = student_code.strip().upper()
# email = email.strip().lower()


