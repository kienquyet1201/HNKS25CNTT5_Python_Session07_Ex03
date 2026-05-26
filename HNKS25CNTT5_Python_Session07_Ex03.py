raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "
cleaned_employees = []

for item in raw_data.split('|'):
    fields = item.split(';')
    if len(fields) == 4:
        emp_id = fields[0].strip().upper()
        name = fields[1].strip().title()
        
        raw_phone = fields[2].strip().replace("-", "")
        phone = "******" + raw_phone[6:] if raw_phone.isdigit() else "Invalid Format"
            
        department = fields[3].strip().upper()
        cleaned_employees.append([emp_id, name, phone, department])

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    if choice not in ['1', '2', '3', '4']:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue
        
    if choice == '1':
        print(f"\n--- CHUỖI DỮ LIỆU GỐC ---\n{raw_data}")
        
    elif choice == '2':
        print("\n--- BÁO CÁO NHÂN SỰ ĐÃ CHUẨN HÓA ---")
        print(f"{'ID':<10} | {'HỌ VÀ TÊN':<20} | {'SỐ ĐIỆN THOẠI':<15} | {'PHÒNG BAN':<10}")
        print("-" * 65)
        for emp in cleaned_employees:
            print(f"{emp[0]:<10} | {emp[1]:<20} | {emp[2]:<15} | {emp[3]:<10}")
            
    elif choice == '3':
        search_id = input("\nNhập mã nhân viên cần tìm: ").strip().upper()
        found = False
        
        for emp in cleaned_employees:
            if emp[0] == search_id:
                print("\nTìm thấy thông tin nhân viên:")
                print(f" - Mã số: {emp[0]}\n - Họ tên: {emp[1]}\n - Số ĐT: {emp[2]}\n - Phòng: {emp[3]}")
                found = True
                break
                
        if not found:
            print("Không tìm thấy nhân viên")
            
    elif choice == '4':
        print("\nThoát chương trình")
        break