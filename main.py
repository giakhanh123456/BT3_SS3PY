print("=== HỆ THỐNG KIOSK NHẬP LIỆU NHÂN SỰ SỐ (MÃ NGUỒN CƠ BẢN) ===")

for i in range(1, 4):
    print(f"--- NHẬP THÔNG TIN NHÂN VIÊN THỨ {i}/3 ---")
    
    ma_nhan_vien = input("Nhập mã nhân viên: ")
    ho_ten = input("Nhập họ và tên nhân viên: ")
    phong_ban = input("Nhập phòng ban công tác: ")
    
    ma_hop_le = False
    for ky_tu in ma_nhan_vien:
        if ky_tu != " ":
            ma_hop_le = True
            break
            
    ten_hop_le = False
    for ky_tu in ho_ten:
        if ky_tu != " ":
            ten_hop_le = True
            break
            
    if ma_hop_le == False or ten_hop_le == False:
        print("CẢNH BÁO: Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.")
        continue
        
    print("========================================")
    print("       PHIẾU HỒ SƠ NHÂN SỰ ĐIỆN TỬ       ")
    print("========================================")
    print(f" Mã nhân viên : {ma_nhan_vien}")
    print(f" Họ và tên    : {ho_ten}")
    print(f" Phòng ban    : {phong_ban if phong_ban != '' else 'Chưa sắp xếp'}")
    print("========================================")