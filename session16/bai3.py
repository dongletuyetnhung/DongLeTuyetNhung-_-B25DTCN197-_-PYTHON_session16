patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]


def validate_gender(gt):
    """Kiểm tra giới tính hợp lệ"""
    gt = gt.strip().lower()
    return gt in ["nam", "nu"]


def find_patient_index(ds, ma_bn):
    """Tìm vị trí bệnh nhân theo mã"""
    ma_bn = ma_bn.strip().upper()

    for i in range(len(ds)):
        if ds[i][0] == ma_bn:
            return i

    return -1


def display_patients(ds):
    """Hiển thị danh sách bệnh nhân"""

    if len(ds) == 0:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return

    print("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")

    for i in range(len(ds)):
        bn = ds[i]

        print(
            f"{i + 1}. Mã: {bn[0]} | "
            f"Tên: {bn[1]} | "
            f"Giới tính: {bn[2]} | "
            f"Bệnh: {bn[3]}"
        )


def add_patient(ds):
    """Tiếp nhận bệnh nhân mới"""

    print("----- TIẾP NHẬN BỆNH NHÂN MỚI -----")

    ma = input("Nhập mã bệnh nhân: ").strip().upper()

    if ma == "":
        print("Mã bệnh nhân không được để trống!")
        return

    if find_patient_index(ds, ma) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return

    ten = input("Nhập tên bệnh nhân: ").strip().title()

    if ten == "":
        print("Tên bệnh nhân không được để trống!")
        return

    while True:
        gt = input("Nhập giới tính Nam/Nu: ")

        if validate_gender(gt):
            gt = gt.strip().title()
            break

        print("Giới tính không hợp lệ, vui lòng nhập lại!")

    benh = input("Nhập chẩn đoán bệnh: ").strip().capitalize()

    bn = [ma, ten, gt, benh]

    ds.append(bn)

    print("Tiếp nhận bệnh nhân thành công!")


def update_diagnosis(ds):
    """Cập nhật chẩn đoán bệnh"""

    print("----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")

    ma = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()

    if ma == "":
        print("Mã bệnh nhân không được để trống!")
        return

    idx = find_patient_index(ds, ma)

    if idx == -1:
        print(f"Không tìm thấy hồ sơ mang mã {ma}!")
        return

    print(f"Tìm thấy bệnh nhân: {ds[idx][1]}")
    print(f"Chẩn đoán hiện tại: {ds[idx][3]}")

    benh_moi = input("Nhập chẩn đoán mới: ").strip().capitalize()

    if benh_moi == "":
        print("Chẩn đoán bệnh không được để trống!")
        return

    ds[idx][3] = benh_moi

    print("Cập nhật chẩn đoán bệnh thành công!")


def search_by_disease(ds):
    """Tìm kiếm bệnh nhân theo tên bệnh"""

    print("----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")

    kw = input("Nhập từ khóa tên bệnh: ").strip()

    if kw == "":
        print("Từ khóa tìm kiếm không được để trống!")
        return

    count = 0

    print("Kết quả tìm kiếm:")

    for bn in ds:
        if kw.lower() in bn[3].lower():
            count += 1

            print(
                f"{count}. Mã: {bn[0]} | "
                f"Tên: {bn[1]} | "
                f"Giới tính: {bn[2]} | "
                f"Bệnh: {bn[3]}"
            )

    if count == 0:
        print("Không tìm thấy bệnh nhân nào phù hợp.")

    print()
    print(
        f"Có tổng cộng {count} bệnh nhân "
        f"mắc bệnh liên quan đến '{kw}'."
    )


while True:
    print("\n===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====")
    print("1. Hiển thị danh sách bệnh nhân")
    print("2. Tiếp nhận bệnh nhân mới")
    print("3. Cập nhật chẩn đoán bệnh theo mã BN")
    print("4. Tìm kiếm và thống kê theo tên bệnh")
    print("5. Thoát chương trình")
    print("===========================================")

    choice = input("Nhập lựa chọn của bạn: ").strip()

    if choice == "1":
        display_patients(patients)

    elif choice == "2":
        add_patient(patients)

    elif choice == "3":
        update_diagnosis(patients)

    elif choice == "4":
        search_by_disease(patients)

    elif choice == "5":
        print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")