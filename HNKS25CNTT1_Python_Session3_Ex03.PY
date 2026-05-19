for i in range(1, 4):
    print(f"===== NHẬP THÔNG TIN NHÂN VIÊN THỨ {i} =====")
    employee_id = input("Nhập mã nhân viên: ")
    employee_name = input("Nhập họ và tên: ")
    department = input("Nhập phòng ban: ")
    if employee_id.strip() == "" or employee_name.strip() == "":
        print("[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.")
        continue
    print("========== PHIẾU HỒ SƠ ĐIỆN TỬ ==========")
    print(f"Mã nhân viên : {employee_id}")
    print(f"Họ và tên    : {employee_name}")
    print(f"Phòng ban    : {department}")
    print("=========================================")
print("Đã hoàn thành nhập hồ sơ cho 3 nhân viên!")