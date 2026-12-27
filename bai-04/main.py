"""Chương trình menu dòng lệnh bảng kê bưu phẩm Viettel Post. Chạy: python main.py"""
from bang_ke import make_offices, add_parcel, merge_all, in_window


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETTEL POST - BẢNG KÊ BƯU PHẨM =====")
    print("1. Xem các bưu cục")
    print("2. Nhận bưu phẩm")
    print("3. Xem bảng kê chung")
    print("4. Xem bưu phẩm trong khung giờ")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. 06:55 | VP1003"."""
    for k, (time, code) in enumerate(rows, 1):
        print("%d. %s | %s" % (k, time, code))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    ds_buu_cuc = make_offices()

    while True:
        show_menu()
        lua_chon = input("Chọn chức năng (1-5): ").strip()

        if lua_chon == "1":
            for stt, (ten_buu_cuc, ds_buu_pham) in enumerate(ds_buu_cuc, 1):
                print("%d. %s: %d bưu phẩm" % (stt, ten_buu_cuc, len(ds_buu_pham)))

        elif lua_chon == "2":
            chuoi_buu_cuc = input("Bưu cục số: ")
            ma_nhap = input("Mã bưu phẩm: ")
            gio_nhap = input("Giờ nhận (HH:MM): ")
            try:
                ma_chuan, ten_buu_cuc = add_parcel(ds_buu_cuc, chuoi_buu_cuc, ma_nhap, gio_nhap)
                print("Đã nhận %s tại bưu cục %s" % (ma_chuan, ten_buu_cuc))
            except ValueError as loi:
                print("Lỗi: %s" % loi)

        elif lua_chon == "3":
            bang_ke, tong_so_sanh = merge_all(ds_buu_cuc)
            show_rows(bang_ke)
            print("Tổng %d bưu phẩm, %d phép so sánh" % (len(bang_ke), tong_so_sanh))

        elif lua_chon == "4":
            gio_bat_dau = input("Giờ bắt đầu (HH:MM): ")
            gio_ket_thuc = input("Giờ kết thúc (HH:MM): ")
            try:
                ket_qua = in_window(ds_buu_cuc, gio_bat_dau, gio_ket_thuc)
                if not ket_qua:
                    print("Không có bưu phẩm trong khung giờ này")
                else:
                    show_rows(ket_qua)
            except ValueError as loi:
                print("Lỗi: %s" % loi)

        elif lua_chon == "5":
            print("Đã thoát chương trình.")
            break

        else:
            print("Lỗi: Vui lòng chọn chức năng từ 1 đến 5")


if __name__ == "__main__":
    main()
