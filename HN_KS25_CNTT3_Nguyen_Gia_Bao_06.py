dictionary_list = [
    {"id": "BK001", "room_name": "Phòng Thảo Luận A", "dictionary_room": "Phòng Marketing", "time_start": 9, "time_end": 12, "time_total": 3, "ranking_time": "Tiêu chuẩn"},
    {"id": "BK002", "room_name": "Phòng Bàn Luận B", "dictionary_room": "Phòng công nghệ thông tin", "time_start": 7, "time_end": 12, "time_total": 5, "ranking_time": "Dài"},
    {"id": "BK003", "room_name": "Phòng Tranh Luận C", "dictionary_room": "Phòng hướng nghiệp", "time_start": 11, "time_end": 12, "time_total": 1, "ranking_time": "Ngắn"}
]

def get_ranking_time(time_total):
    if time_total < 2: 
        return "Ngắn"
    elif time_total < 4: 
      return "Tiêu chuẩn"
    elif time_total < 6: 
      return "Dài"
    else: 
      return "Quá tải"

def display_bookings(data_list):
    print("\n=== DANH SÁCH LỊCH ĐẶT PHÒNG ===")
    if not data_list:
        print("Danh sách hiện đang trống!")
        return
    print(f"{'Mã BK':<10} | {'Tên Phòng Họp':<20} | {'Phòng Ban Đặt':<25} | {'Bắt Đầu':<8} | {'Kết Thúc':<8} | {'Thời Lượng':<12} | {'Phân Loại':<15}")
    print("-" * 115)
    for item in data_list:
        print(f"{item['id']:<10} | {item['room_name']:<20} | {item['dictionary_room']:<25} | {item['time_start']:<8} | {item['time_end']:<8} | {item['time_total']:<12} | {item['ranking_time']:<15}")

def create_booking(data_list):
    print("\n--- ĐĂNG KÝ LỊCH ĐẶT PHÒNG MỚI ---")
    while True:
        booking_id = input("Nhập mã định danh lượt đặt: ").strip()
        if not booking_id:
            print("Mã định danh không được để trống!")
            continue
        is_duplicate = False
        for item in data_list:
            if item["id"] == booking_id:
                is_duplicate = True
                break
        if is_duplicate:
            print("Mã định danh lượt đặt đã tồn tại! Vui lòng nhập mã khác.")
        else:
            break

    while True:
        room_name = input("Nhập tên phòng họp: ").strip()
        if room_name: 
            break
        print("Tên phòng họp không được để trống!")

    while True:
        dept_name = input("Nhập tên người/Phòng ban đặt: ").strip()
        if dept_name: 
            break
        print("Tên người/Phòng ban đặt không được để trống!")

    while True:
        try:
            time_start = int(input("Nhập giờ bắt đầu sử dụng (0-24): "))
            if 0 <= time_start <= 24: break
            print("Giờ bắt đầu phải nằm trong khoảng từ 0 đến 24!")
        except ValueError:
            print("Vui lòng nhập số nguyên hợp lệ!")

    while True:
        try:
            time_end = int(input("Nhập giờ kết thúc sử dụng (0-24): "))
            if 0 <= time_end <= 24:
                if time_end > time_start: break
                print("Giờ kết thúc bắt buộc phải lớn hơn giờ bắt đầu!")
            else:
                print("Giờ kết thúc phải nằm trong khoảng từ 0 đến 24!")
        except ValueError:
            print("Vui lòng nhập số nguyên hợp lệ!")

    time_total = time_end - time_start
    ranking_time = get_ranking_time(time_total)

    new_booking = {
        "id": booking_id,
        "room_name": room_name,
        "dictionary_room": dept_name,
        "time_start": time_start,
        "time_end": time_end,
        "time_total": time_total,
        "ranking_time": ranking_time
    }
    data_list.append(new_booking)
    print("Đăng ký lịch đặt phòng mới thành công!")

def delete_booking(data_list):
    print("\n--- HỦY/XÓA LỊCH ĐẶT PHÒNG ---")
    delete_id = input("Nhập mã định danh lượt đặt cần hủy: ").strip()
    found_item = None
    for item in data_list:
        if item["id"] == delete_id:
            found_item = item
            break

    if found_item:
        confirm = input(f"Bạn có chắc muốn hủy lịch đặt phòng '{found_item['id']}' này không? (Y/N): ").strip()
        if confirm.upper() == 'Y':
            data_list.remove(found_item)
            print("Đã hủy lịch đặt phòng thành công!")
        else:
            print("Đã hủy thao tác xóa.")
    else:
        print("Không tìm thấy mã lượt đặt phòng!")

def statistical_density(data_list):
    print("\n=== THỐNG KÊ MẬT ĐỘ SỬ DỤNG ===")
    count_short = 0
    count_standard = 0
    count_long = 0
    count_overload = 0

    for item in data_list:
        match item["ranking_time"]:
            case "Ngắn": 
                count_short += 1
            case "Tiêu chuẩn": 
                count_standard += 1
            case "Dài": 
                count_long += 1
            case "Quá tải": 
                count_overload += 1

    print(f"Số lượng lượt đặt thuộc nhóm [Ngắn]: {count_short}")
    print(f"Số lượng lượt đặt thuộc nhóm [Tiêu chuẩn]: {count_standard}")
    print(f"Số lượng lượt đặt thuộc nhóm [Dài]: {count_long}")
    print(f"Số lượng lượt đặt thuộc nhóm [Quá tải]: {count_overload}")


while True:
    choice = input("""
====== HỆ THỐNG QUẢN LÝ ĐẶT PHÒNG HỌP CLI ======
1. Hiển thị danh sách lịch đặt
2. Đăng ký lịch đặt phòng mới
3. Cập nhật thông tin lịch hẹn
4. Hủy/Xóa lịch đặt phòng
5. Tìm kiếm lịch đặt phòng
6. Thống kê mật độ sử dụng
7. Phân loại khung giờ tự động (Rà soát hệ thống)
8. Thoát chương trình
================================================
Mời nhập lựa chọn (1 - 8): """).strip()

    match choice:
        case '1':
            display_bookings(dictionary_list)
        case '2':
            create_booking(dictionary_list)
        case '3':
           pass
        case '4':
            delete_booking(dictionary_list)
        case '5':
            pass
        case '6':
            statistical_density(dictionary_list)
        case '7':
            pass
        case '8':
            print("Thoát chương trình!")
            break
        case _:
            print("Lựa chọn không hợp lệ! Mời nhập lại (1 - 8)")