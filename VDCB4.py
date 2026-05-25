# Giải pháp 1: Ép kiểu trực tiếp (Inline Casting), ép kiểu ngay trên dòng lệnh nhận dữ liệu từ hàm input().
# Giải pháp 2: Ép kiểu qua biến trung gian (Step-by-step Casting), nhập tất cả dữ liệu dưới dạng chuỗi thô trước, sau đó tạo ra các biến mới để lưu giá trị đã ép kiểu.

ma_benh_nhan = input("Nhập mã bệnh nhân: ")
nhiet_do = float(input("Nhập nhiệt độ cơ thể: ")) 
nhip_tim = int(input("Nhập nhịp tim: "))          

print("\n--- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ---")
print(f"Mã bệnh nhân: {ma_benh_nhan.upper()}")
print(f"Nhiệt độ cơ thể: {nhiet_do} độ C")
print(f" => Kiểu dữ liệu hệ thống ghi nhận: {type(nhiet_do)}")
print(f"Nhịp tim: {nhip_tim} nhịp/phút")
print(f" => Kiểu dữ liệu hệ thống ghi nhận: {type(nhip_tim)}")
print("-----------------------------------")
print("Thông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối!")