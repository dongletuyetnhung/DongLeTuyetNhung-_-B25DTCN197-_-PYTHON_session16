blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]


def find_blood_index(inventory, blood_id):
    """Tìm vị trí túi máu theo mã"""

    blood_id = blood_id.strip().upper()

    for i in range(len(inventory)):
        info = inventory[i].rsplit("-", 4)

        if info[0] == blood_id:
            return i

    return -1


def display_inventory(inventory):
    """Hiển thị danh sách kho máu"""

    if len(inventory) == 0:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    total_volume = 0

    print("--- DANH SÁCH KHO MÁU ---")
    print("Mã Túi | Người Hiến       | Nhóm Máu | Thể Tích | Ngày Hết Hạn")
    print("-" * 62)

    for item in inventory:
        info = item.rsplit("-", 4)

        blood_id = info[0]
        donor = info[1]
        blood_group = info[2]
        volume = int(info[3])
        expiry = info[4]

        total_volume += volume

        print(
            f"{blood_id:<6} | "
            f"{donor:<16} | "
            f"{blood_group:<8} | "
            f"{volume:<7} | "
            f"{expiry}"
        )

    print("-" * 62)
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")


def add_blood_bag(inventory):
    """Nhập túi máu mới"""

    print("\n--- NHẬP TÚI MÁU MỚI ---")

    blood_id = input("Nhập mã túi máu mới: ").strip().upper()

    if blood_id == "":
        print("Lỗi: Mã túi máu không được để trống!")
        return

    if find_blood_index(inventory, blood_id) != -1:
        print(f"Lỗi: Mã túi máu {blood_id} đã tồn tại! Vui lòng nhập mã khác.")
        return

    donor = input("Nhập tên người hiến: ").strip().title()

    if donor == "":
        print("Lỗi: Tên người hiến không được để trống!")
        return

    blood_group = input("Nhập nhóm máu: ").strip().upper()

    volume = input("Nhập thể tích (ml): ").strip()

    if not volume.isdigit() or int(volume) <= 0:
        print("Lỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return

    expiry = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()

    blood_bag = "-".join([
        blood_id,
        donor,
        blood_group,
        volume,
        expiry
    ])

    inventory.append(blood_bag)

    print(f"\nThành công: Đã nhập túi máu {blood_id} vào kho!")


def update_expiry(inventory):
    """Cập nhật ngày hết hạn"""

    print("\n--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")

    blood_id = input("Nhập mã túi máu cần cập nhật: ").strip().upper()

    if blood_id == "":
        print("Lỗi: Mã túi máu không được để trống!")
        return

    idx = find_blood_index(inventory, blood_id)

    if idx == -1:
        print(f"Lỗi: Không tìm thấy túi máu {blood_id} trong kho!")
        return

    expiry = input("Nhập ngày hết hạn mới: ").strip()

    info = inventory[idx].rsplit("-", 4)

    info[4] = expiry

    inventory[idx] = "-".join(info)

    print(f"\nThành công: Đã cập nhật ngày hết hạn cho túi máu {blood_id}!")


def remove_blood_bag(inventory):
    """Xuất hoặc hủy túi máu"""

    print("\n--- XUẤT / HỦY TÚI MÁU ---")

    blood_id = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()

    if blood_id == "":
        print("Lỗi: Mã túi máu không được để trống!")
        return

    idx = find_blood_index(inventory, blood_id)

    if idx == -1:
        print(f"Lỗi: Không tìm thấy túi máu {blood_id} trong kho!")
        return

    inventory.pop(idx)

    print(f"\nThành công: Đã xuất túi máu {blood_id} khỏi kho!")


def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===")
        print("1. Xem danh sách túi máu trong kho")
        print("2. Nhập túi máu mới")
        print("3. Gia hạn / Sửa ngày hết hạn")
        print("4. Xuất / Hủy túi máu")
        print("5. Thoát chương trình")
        print("========================================")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            display_inventory(blood_inventory)

        elif choice == "2":
            add_blood_bag(blood_inventory)

        elif choice == "3":
            update_expiry(blood_inventory)

        elif choice == "4":
            remove_blood_bag(blood_inventory)

        elif choice == "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")


main()