"""
1. Phân tích lỗi
    - Vì sao transaction.strip() không làm thay đổi trực tiếp chuỗi ban đầu?
        Vì chuỗi trong python có tính bất biến, không thể sửa trực tiếp mà cần phải lưu biến sửa vào một biến mới
    - Chuỗi giao dịch thực tế được phân tách bằng ký tự nào?
        Chuỗi giao dịch thực tế được phân tách bằng ký tự "|"
    - Vì sao transaction.split("-") là sai?
        Vì tách bằng dấu "|" chứ không phải dấu "-"
    - Sau khi tách bằng sai delimiter, dữ liệu trong parts bị lệch như thế nào?
        Dữ liệu trong parts không được tách, bởi chuỗi không tồn tại dấu "-"
    - Vì sao cần .strip() lại từng phần sau khi split()?
        Để xóa phần thừa ở 2 bên khi đã tách
    - Vì sao cần chuyển amount từ chuỗi sang số trước khi định dạng tiền?
        Để điều chỉnh định dạng 
"""

transaction = "     nguyEN vAn a | PYTHON-01 | 15000000 | paid      "

new_transaction = transaction.strip()

parts = new_transaction.split("|")

student_name = parts[0].title()
course_code = parts[1]
amount = float(parts[2])
status = parts[3].upper()

print("Học viên:", student_name)
print("Khóa học:", course_code)
print(f"Số tiền: {amount: ,}")
print("Trạng thái:", status)