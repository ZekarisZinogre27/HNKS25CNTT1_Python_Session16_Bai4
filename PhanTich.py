# I. Phân tích Thiết kế Hàm

# Để tránh việc viết code dồn cục và tối ưu hóa khả năng tái sử dụng, hệ thống được thiết kế thêm
# hàm phụ trợ `find_patient_index` nhằm phục vụ cho cả chức năng kiểm tra trùng mã (Chức năng 2) lẫn tìm
# kiếm bệnh nhân để cập nhật (Chức năng 3). Năm hiện tại được lấy là 2026.

# 1. Hàm phụ trợ: `find_patient_index(records, patient_id)`

# Input: `records` (List[str]), `patient_id` (str)
# Output: `int` (Trả về chỉ số `index` nếu tìm thấy, ngược lại trả về `-1`)
# Mô tả luồng xử lý:
# 1. Duyệt qua từng phần tử trong danh sách `records` kèm theo chỉ số của nó.
# 2. Tách chuỗi theo ký tự `-`. Phần tử đầu tiên chính là mã bệnh nhân.
# 3. So sánh mã bệnh nhân này (sau khi xóa khoảng trắng và viết hoa) với `patient_id`. Nếu trùng, trả về `index`.
# 4. Nếu duyệt hết danh sách không thấy, trả về `-1`.



# 2. Chức năng 1: `display_records(records)`

# Input: `records` (List[str])
# Output: `None` (In trực tiếp ra màn hình)
# Mô tả luồng xử lý:
# 1. Kiểm tra nếu độ dài danh sách bằng 0 thì in thông báo hệ thống trống.
# 2. Ngược lại, in tiêu đề bảng. Duyệt qua từng chuỗi bệnh nhân, sử dụng `.split("-")` để bóc tách: Mã BN, Tên BN, Năm sinh, Chẩn đoán.
# 3. Sử dụng kỹ thuật định dạng chuỗi (f-string) căn lề trái, phải giống bài mẫu để hiển thị thông tin trực quan.



# 3. Chức năng 2: `add_patient(records)`

# Input: `records` (List[str])
# Output: `None`
# Mô tả luồng xử lý:
# 1. Yêu cầu nhập Mã BN. Chuẩn hóa bằng cách `.strip().upper()`.
# 2. Gọi hàm `find_patient_index`. Nếu kết quả khác `-1`, báo lỗi trùng mã và kết thúc lượt.
# 3. Yêu cầu nhập Tên BN, thay thế dấu `-` thành khoảng trắng bằng `.replace("-", " ")`, chuẩn hóa viết hoa chữ cái đầu từng từ bằng `.title()`.
# 4. Chạy vòng lặp kiểm tra Năm sinh: phải là số (`.isdigit()`) và nằm trong khoảng từ `1900` đến `2026`. Nếu sai, bắt nhập lại.
# 5. Yêu cầu nhập Chẩn đoán, thay thế dấu `-` thành khoảng trắng, chuẩn hóa viết hoa chữ cái đầu tiên của chuỗi bằng `.capitalize()`.
# 6. Sử dụng `.join()` hoặc f-string nối 4 thuộc tính lại bằng dấu `-` rồi `.append()` vào `records`.



# 4. Chức năng 3: `update_diagnosis(records)`

# Input: `records` (List[str])
# Output: `None`
# Mô tả luồng xử lý:
# 1. Yêu cầu nhập Mã BN cần sửa, chuẩn hóa chuỗi.
# 2. Gọi hàm `find_patient_index` để tìm vị trí `index`. Nếu bằng `-1`, báo lỗi không tìm thấy.
# 3. Nếu tìm thấy, tách chuỗi cũ tại vị trí `index` thành một List các thuộc tính để lấy Tên và Chẩn đoán cũ hiển thị ra màn hình.
# 4. Yêu cầu nhập Chẩn đoán mới, xử lý thay thế dấu `-` và chuẩn hóa bằng `.capitalize()`.
# 5. Cập nhật phần tử chẩn đoán trong List tạm thời, sau đó nối lại thành chuỗi bằng dấu `-` và gán đè vào `records[index]`.


# 5. Chức năng 4: `generate_age_report(records)`

# Input: `records` (List[str])
# Output: `None`
# Mô tả luồng xử lý:
# 1. Khởi tạo 3 biến đếm: `tre_em = 0`, `truong_thanh = 0`, `cao_tuoi = 0`.
# 2. Duyệt qua từng bản ghi trong `records`, tách lấy thành phần Năm sinh, chuyển sang kiểu số nguyên (`int`).
# 3. Tính toán: $Tuổi = 2026 - Năm\ sinh$.
# 4. Phân loại tuổi vào các nhóm dựa trên điều kiện bài toán và tăng biến đếm tương ứng.
# 5. In kết quả báo cáo ra màn hình.

# II. Triển khai mã nguồn python

# Dữ liệu ban đầu (Mock data)
patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]

def find_patient_index(records, patient_id):
    """Hàm phụ trợ tìm vị trí index của bệnh nhân qua Mã BN"""
    for index, record in enumerate(records):
        info = record.split("-")
        if info[0].strip().upper() == patient_id.strip().upper():
            return index
    return -1

def display_records(records):
    """Chức năng 1: Xem danh sách hồ sơ bệnh án"""
    if len(records) == 0:
        print("Hệ thống hiện chưa có hồ sơ nào.")
    else:
        print("--- DANH SÁCH BỆNH NHÂN --------------------------------------------------")
        for index, record in enumerate(records):
            info = record.split("-")
            p_id = info[0]
            p_name = info[1]
            p_year = info[2]
            p_diag = info[3]
            print(f"{index + 1}. [{p_id}] {p_name:<20} | Năm sinh: {p_year} | Chẩn đoán: {p_diag}")
        print("--------------------------------------------------------------------------")

def add_patient(records):
    """Chức năng 2: Thêm hồ sơ bệnh nhân mới"""
    print("\n--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")
    p_id = input("Nhập mã bệnh nhân: ").strip().upper()
    
    # Bẫy 2: Kiểm tra trùng mã bệnh nhân
    if find_patient_index(records, p_id) != -1:
        print("\nMã bệnh nhân đã tồn tại!")
        return

    # Nhập và xử lý tên bệnh nhân
    p_name = input("Nhập tên bệnh nhân: ").strip()
    p_name = p_name.replace("-", " ").title()

    # Bẫy 1: Nhập và kiểm tra năm sinh hợp lệ
    while True:
        p_year_str = input("Nhập năm sinh: ").strip()
        if not p_year_str.isdigit():
            print("\nNăm sinh không hợp lệ, vui lòng nhập lại!")
            continue
        
        p_year = int(p_year_str)
        if p_year < 1900 or p_year > 2026:
            print("\nNăm sinh không hợp lệ, vui lòng nhập lại!")
        else:
            break

    # Nhập và xử lý chẩn đoán
    p_diag = input("Nhập chẩn đoán: ").strip()
    p_diag = p_diag.replace("-", " ").capitalize()

    # Ghép chuỗi và thêm vào danh sách
    new_record = f"{p_id}-{p_name}-{p_year}-{p_diag}"
    records.append(new_record)
    print("\nThêm hồ sơ bệnh nhân thành công!")
    print("Sau khi chuẩn hóa, dữ liệu được lưu là:")
    print(new_record)

def update_diagnosis(records):
    """Chức năng 3: Cập nhật chẩn đoán theo Mã BN"""
    print("\n--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")
    p_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()
    
    # Bẫy 3: Mã bệnh nhân không tồn tại
    index = find_patient_index(records, p_id)
    if index == -1:
        print(f"\nKhông tìm thấy bệnh nhân mang mã {p_id}!")
        return

    # Tách chuỗi cũ để lấy thông tin hiển thị
    info = records[index].split("-")
    print(f"\nTìm thấy bệnh nhân: {info[1]}")
    print(f"Chẩn đoán hiện tại: {info[3]}")
    
    # Nhập chẩn đoán mới và xử lý
    new_diag = input("Nhập chẩn đoán mới: ").strip()
    new_diag = new_diag.replace("-", " ").capitalize()
    
    # String là bất biến -> Thay đổi trên List rồi ghép lại gán đè
    info[3] = new_diag
    updated_record = "-".join(info)
    records[index] = updated_record
    
    print("\nCập nhật chẩn đoán thành công!")
    print("Dữ liệu mới được lưu:")
    print(updated_record)

def generate_age_report(records):
    """Chức năng 4: Báo cáo phân loại theo độ tuổi"""
    current_year = 2026
    tre_em = 0
    truong_thanh = 0
    cao_tuoi = 0

    for record in records:
        info = record.split("-")
        birth_year = int(info[2])
        age = current_year - birth_year
        
        if age < 16:
            tre_em += 1
        elif age <= 60:
            truong_thanh += 1
        else:
            cao_tuoi += 1

    print("\n--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    print(f"Trẻ em: {tre_em} bệnh nhân")
    print(f"Trưởng thành: {truong_thanh} bệnh nhân")
    print(f"Người cao tuổi: {cao_tuoi} bệnh nhân")
    print("--------------------------------------")

def main():
    while True:
        choice = input("""\n===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====
1. Xem danh sách hồ sơ bệnh án
2. Thêm hồ sơ bệnh nhân mới
3. Cập nhật chẩn đoán theo Mã BN
4. Báo cáo phân loại theo độ tuổi
5. Thoát chương trình
================================================== 
Chọn chức năng (1-5): """)
        
        # Bẫy menu: Kiểm tra đầu vào số hợp lệ giống file mẫu
        if not choice.isdigit():
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5!")
            continue
            
        choice = int(choice)
        if choice == 1:
            display_records(patient_records)
        elif choice == 2:
            add_patient(patient_records)
        elif choice == 3:
            update_diagnosis(patient_records)
        elif choice == 4:
            generate_age_report(patient_records)
        elif choice == 5:
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại từ 1 đến 5!")

if __name__ == "__main__":
    main()