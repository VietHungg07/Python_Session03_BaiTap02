#Qua code trên code chạy bình thường nhưng lỗi logic gây ra ngay cong 0 nhung van thông báo là do thiếu continue dẫn đến code vẫn tiếp tục chạy in tiếp



print (" --- HỆ THỐNG GỬI EMAIL THƯỜNG TẾT --- ")

# Vòng Lặp chạy đúng 3 Lần cho 3 nhân viên
for employee_number in range(1, 4):
    print(" --- Đang xu ly nhan vien so", employee_number, " -- ")

# Yêu cầu kế toán nhập dữ liệu
    working_days = int(input("Nhập số ngay cong trong thang: "))

# Kiểm tra diều kiện
    if working_days == 0:
        print ("CANH BAO: Nhan vien nghi ca thang. Khong xet duyet thuong.")
        continue
    bonus_amount = working_days * 200000
    print("-> Đã gui Email: Chúc mừng nhận dược", bonus_amount, "VNĐ tien thưong!")
    print("-----------------------------------------------------------\n")
print (f"Đa hoan tat qua trình duyệt thưởng cho 3 nhân viên!")

