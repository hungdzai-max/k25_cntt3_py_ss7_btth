# Dữ liệu thô ban đầu
raw_input = "   nGuyen vaN aN  ;  2004   "

# Vòng lặp while để duy trì menu liên tục
while True:
    # Hiển thị menu hệ thống
    print("\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("=====================================")
    
    # Nhập lựa chọn từ người dùng
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    # Xử lý các chức năng theo lựa chọn
    if choice == "1":
        print(f"\nChuỗi dữ liệu gốc: '{raw_input}'")
        
    elif choice == "2":
        # Bóc tách họ tên và năm sinh bằng dấu phân tách ';'
        parts = raw_input.split(";")
        name_part = parts[0].strip()
        year_part = parts[1].strip()
        
        # Chuẩn hóa định dạng chữ hoa đầu từ (Title Case)
        clean_name = name_part.title()
        
        # Tính toán tuổi (Giả định năm hiện tại là 2026)
        age = 2026 - int(year_part)
        
        # In kết quả gọn gàng
        print("\n--- KẾT QUẢ CHUẨN HÓA ---")
        print(f"Họ và tên: {clean_name}")
        print(f"Tuổi     : {age} tuổi")
        
    elif choice == "3":
        # Bước 1: Tách họ tên và năm sinh từ chuỗi thô
        parts = raw_input.split(";")
        name_part = parts[0].strip()
        year_part = parts[1].strip()
        
        # Bước 2: Phân tách Họ, Tên đệm và Tên chính bằng khoảng trắng
        name_words = name_part.split()
        ho = name_words[0]
        ten_dem = name_words[1]
        ten_chinh = name_words[2]
        
        # Bước 3: Tạo Email (Chữ cái đầu họ + Chữ cái đầu tên đệm + Tên chính) viết thường
        email_prefix = ho[0] + ten_dem[0] + ten_chinh
        email = f"{email_prefix.lower()}@company.com"
        
        # Bước 4: Tạo Mã ID (Tên chính viết hoa + 2 số cuối năm sinh)
        id_code = ten_chinh.upper() + year_part[-2:]
        
        # Bước 5: Định dạng Thẻ thành viên vuông vức bằng f-string
        clean_name = name_part.title()
        print("\n+-----------------------------------+")
        print(f"|           THẺ THÀNH VIÊN          |")
        print("+-----------------------------------+")
        print(f"| Họ tên: {clean_name:<26} |")
        print(f"| Mã ID : {id_code:<26} |")
        print(f"| Email : {email:<26} |")
        print("+-----------------------------------+")
        
    elif choice == "4":
        print("\nCảm ơn bạn đã sử dụng hệ thống. Chào tạm biệt!")
        break # Thoát khỏi vòng lặp và kết thúc chương trình
        
    else:
        # Xử lý ngoại lệ khi nhập sai lựa chọn
        print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")
