print("--- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN ---")

patient_name = input("Nhập họ và tên bệnh nhân: ")
medical_record_id = input("Nhập mã bệnh án (VD: BA1024): ")
department_name = input("Nhập khoa/phòng khám chỉ định: ")

print("\--- PHIẾU KHÁM BỆNH ĐIỆN TỬ ---")
print(
    "Bệnh nhân:",
    patient_name,
    "- Mã BA:",
    medical_record_id,
    "- Chuyển tới:",
    department_name
)


# Dùng input để nhập dữ liệu chuỗi.
# Dùng print để xuất phiếu khám đúng định dạng.
# Hệ thống giúp lưu và hiển thị thông tin bệnh nhân rõ ràng.