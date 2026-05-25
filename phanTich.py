# Input:
#   choice: str
#   find_id: str
# Output:
#   Menu: str
#   Chức năng 1: raw_data: str
#   Chức năng 2: bảng thông tin: str
#   Chức năng 3: Kết quả tìm kiếm: str
#   Chức năng 4: Thông báo kết thúc:L str
#   Nhập sai lựa chọn: Thông báo không hợp lệ: str

# Tách chuỗi: split
# Xử lý id: strip().upper()
# Xử lý tên: strip().title()
# Xử lý số điện thoại: replace('-', '').strip() dùng isdigit() để kiểm tra ký tự không phải số
# Xử lý phòng ban: upper().strip()

raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "
while True:
    print('''
===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====
1. Hiển thị chuỗi dữ liệu gốc
2. Chuẩn hóa dữ liệu và in báo cáo
3. Tìm kiếm nhân viên theo mã ID
4. Thoát chương trình
    ''')
    choice = input('Nhập lựa chọn: ').strip()
    if choice == '1':
        print(raw_data)
    elif choice == '2':
        print('ID        |Name                |Phone number   |Department')
        employee_list = raw_data.split('|')
        for i in range(len(employee_list)):
            information_list = employee_list[i].split(';')
            employee_id = information_list[0].upper().strip()
            full_name = information_list[1].title().strip()
            phone_number = information_list[2].strip()
            phone_number = phone_number.replace('-', '')
            department = information_list[3].upper().strip()
            if phone_number.isdigit():
                phone_number = '******' + phone_number[6:]
            else:
                phone_number = 'Invalid Format'
            print(f'{employee_id:<10}|{full_name:<20}|{phone_number:<15}|{department:<10}')
    elif choice == '3':
        find_id = input('Nhập mã nhân viên cần tìm: ').strip().upper()
        find_check = False
        employee_list = raw_data.split('|')
        for i in range(len(employee_list)):
            information_list = employee_list[i].split(';')
            employee_id = information_list[0].upper().strip()
            full_name = information_list[1].title().strip()
            phone_number = information_list[2].strip()
            phone_number = phone_number.replace('-', '')
            department = information_list[3].upper().strip()
            if phone_number.isdigit():
                phone_number = '******' + phone_number[6:]
            else:
                phone_number = 'Invalid Format'
            if employee_id == find_id:
                print(f'{employee_id} | {full_name} | {phone_number} | {department}')
                find_check = True
                break
        if not(find_check):
            print('Không tìm thấy nhân viên')
    elif choice == '4':
        print('Thoát chương trình')
        break
    else:
        print('Lựa chọn không hợp lệ, vui lòng nhập lại!')
