raw_input = "   nGuyen vaN aN  ;  2004   "

while True:
    print('HỆ THỐNG XỬ LÝ THÀNH VIÊN')
    print('1. Hiển thị chuỗi dữ liệu gốc')
    print('2. Chuẩn hóa họ tên và tính tuổi')
    print('3. Tạo mã ID và Email tự động')
    print('4. Thoát chương trình')

    choice = int(input('Nhập lựa chọn của bạn(1-4): '))
    match choice:
        case 1:
            print(f'Chuỗi dữ liệu gốc hiện tại: \n {raw_input}')
        case 2: 
            raw = raw_input.split(';')
            full_name = raw[0].strip().title()
            date = int(raw[1].strip())

            year = 2026
            age = year - date
            print('Kết quả chuẩn hóa dữ liệu: ')
            print(f'Họ và tên: {full_name}')
            print(f'Tuổi hiện tại: {age} tuổi')
        case 3:
            raw = raw_input.split(';')
            full_name = raw[0].strip().title()
            date = raw[1].strip()

            name_elements = full_name.split()
        
            surname = name_elements[0]
            name = name_elements[-1]
            middle_name = name_elements[1:-1]
        
            email_check = surname[0]
            for i in middle_name:
                email_check += i[0]
            email_check += name
            email = f"{email_check.lower()}@company.com"
        
            id_code = f"{name.upper()}{date[-2:]}"
            print(f" THẺ THÀNH VIÊN MỚI ")
            print(f" Họ và tên: {full_name} ")
            print(f" Mã số ID:  {id_code} ")
            print(f" Email:     {email} ")
        case 4:
            print('Thoát chương trình')
            break
        case _:
            print('Lựa chọn không hợp lệ!')