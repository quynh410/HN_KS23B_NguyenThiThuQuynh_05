import csv
import os

TEN_FILE = "dataCauThu.csv"


def tinh_diem_danh_hieu(ct):
    diem_thanh_tich = (ct["ban_thang"] * 2) + ct["kien_tao"]
    ct["diem_thanh_tich"] = diem_thanh_tich

    if diem_thanh_tich > 40:
        ct["danh_hieu"] = "Vang"
    elif diem_thanh_tich > 20:
        ct["danh_hieu"] = "Bac"
    else:
        ct["danh_hieu"] = "Dong"


def doc_file():
    ds = []
    if not os.path.exists(TEN_FILE):
        print("Không tìm thấy file data.csv!")
        return ds

    with open(TEN_FILE, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            ct = {
                "ma_ct": row["ma_ct"],
                "ten_ct": row["ten_ct"],
                "so_tran": int(row["so_tran"]),
                "ban_thang": int(row["ban_thang"]),
                "kien_tao": int(row["kien_tao"]),
            }
            tinh_diem_danh_hieu(ct)
            ds.append(ct)
    return ds


def ghi_file(ds):
    with open(TEN_FILE, "w", encoding="utf-8", newline="") as f:
        fieldnames = [
            "ma_ct",
            "ten_ct",
            "so_tran",
            "ban_thang",
            "kien_tao",
            "diem_thanh_tich",
            "danh_hieu",
        ]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for ct in ds:
            writer.writerow(ct)


def hien_thi(ds):
    if not ds:
        print("Danh sách trống.")
        return

    print("\n{:<10} {:<20} {:<10} {:<12} {:<12} {:<10} {:<10}".format(
        "Ma CT", "Ten", "So tran", "Ban thang", "Kien tao", "Diem", "Danh hieu"
    ))
    print("=" * 90)

    for ct in ds:
        print("{:<10} {:<20} {:<10} {:<12} {:<12} {:<10} {:<10}".format(
            ct["ma_ct"],
            ct["ten_ct"],
            ct["so_tran"],
            ct["ban_thang"],
            ct["kien_tao"],
            ct["diem_thanh_tich"],
            ct["danh_hieu"],
        ))


def nhap_so(prompt, min_val=0):
    while True:
        try:
            n = int(input(prompt))
            if n >= min_val:
                return n
            print(f"Giá trị phải >= {min_val}")
        except ValueError:
            print("Phải nhập số nguyên!")


def them_moi(ds):
    ma_ct = input("Nhập mã cầu thủ: ").strip()
    for ct in ds:
        if ct["ma_ct"] == ma_ct:
            print("Mã đã tồn tại!")
            return

    ten_ct = input("Nhập tên cầu thủ: ").strip()
    so_tran = nhap_so("Nhập số trận: ")
    ban_thang = nhap_so("Nhập bàn thắng: ")
    kien_tao = nhap_so("Nhập kiến tạo: ")

    ct = {
        "ma_ct": ma_ct,
        "ten_ct": ten_ct,
        "so_tran": so_tran,
        "ban_thang": ban_thang,
        "kien_tao": kien_tao,
    }

    tinh_diem_danh_hieu(ct)
    ds.append(ct)
    print("Đã thêm cầu thủ thành công!")


def cap_nhat(ds):
    ma_ct = input("Nhập mã cầu thủ cần cập nhật: ").strip()
    for ct in ds:
        if ct["ma_ct"] == ma_ct:
            ct["ban_thang"] = nhap_so("Bàn thắng mới: ")
            ct["kien_tao"] = nhap_so("Kiến tạo mới: ")
            tinh_diem_danh_hieu(ct)
            print("Đã cập nhật!")
            return
    print("Không tìm thấy cầu thủ!")


def xoa_ct(ds):
    ma_ct = input("Nhập mã cầu thủ cần xoá: ").strip()
    for i, ct in enumerate(ds):
        if ct["ma_ct"] == ma_ct:
            ds.pop(i)
            print("Đã xoá!")
            return
    print("Không tìm thấy cầu thủ!")


def tim_kiem(ds):
    key = input("Nhập từ khoá tìm kiếm: ").lower()
    kq = [ct for ct in ds if key in ct["ma_ct"].lower() or key in ct["ten_ct"].lower()]

    if not kq:
        print("Không tìm thấy!")
    else:
        hien_thi(kq)


def sap_xep(ds):
    ds.sort(key=lambda x: x["diem_thanh_tich"], reverse=True)
    print("Đã sắp xếp theo điểm giảm dần!")
    hien_thi(ds)


def thong_ke(ds):
    dem_vang = dem_bac = dem_dong = 0

    for ct in ds:
        if ct["danh_hieu"] == "Vang":
            dem_vang += 1
        elif ct["danh_hieu"] == "Bac":
            dem_bac += 1
        else:
            dem_dong += 1

    print("\n--- THỐNG KÊ DANH HIỆU ---")
    print("Vàng :", dem_vang)
    print("Bạc  :", dem_bac)
    print("Đồng :", dem_dong)
    print("Tổng :", len(ds))


def ve_bieu_do(ds):
    try:
        import matplotlib.pyplot as plt
    except:
        print("Chưa cài matplotlib")
        return

    dem = {"Vang": 0, "Bac": 0, "Dong": 0}
    for ct in ds:
        dem[ct["danh_hieu"]] += 1

    plt.pie(dem.values(), labels=dem.keys(), autopct="%1.1f%%")
    plt.title("Thống kê cầu thủ")
    plt.show()


def in_menu():
    print("\n========= MENU =========")
    print("1. Hiển thị")
    print("2. Thêm")
    print("3. Cập nhật")
    print("4. Xoá")
    print("5. Tìm kiếm")
    print("6. Sắp xếp")
    print("7. Thống kê")
    print("8. Vẽ biểu đồ")
    print("9. Lưu file")
    print("0. Thoát")


def main():
    ds_cau_thu = doc_file()
    print("Số cầu thủ đọc từ file:", len(ds_cau_thu))
    print("Chào mừng bạn!")

    while True:
        in_menu()
        chon = input("Chọn: ")

        if chon == "1":
            hien_thi(ds_cau_thu)
        elif chon == "2":
            them_moi(ds_cau_thu)
        elif chon == "3":
            cap_nhat(ds_cau_thu)
        elif chon == "4":
            xoa_ct(ds_cau_thu)
        elif chon == "5":
            tim_kiem(ds_cau_thu)
        elif chon == "6":
            sap_xep(ds_cau_thu)
        elif chon == "7":
            thong_ke(ds_cau_thu)
        elif chon == "8":
            ve_bieu_do(ds_cau_thu)
        elif chon == "9":
            ghi_file(ds_cau_thu)
            print("Đã lưu file!")
        elif chon == "0":
            ghi_file(ds_cau_thu)
            print("Thoát chương trình!")
            break
        else:
            print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()