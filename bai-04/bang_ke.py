"""Bảng kê bưu phẩm trong ngày của Viettel Post: trộn danh sách đã xếp của nhiều bưu cục thành một bảng kê."""


def make_offices():
    """Có sẵn. Dữ liệu mẫu: list các cặp (tên bưu cục, list (giờ nhận, mã bưu phẩm) đã xếp theo giờ)."""
    return [("Cầu Giấy", [("07:10", "VP1001"), ("08:40", "VP1004"), ("10:05", "VP1007")]),
            ("Hà Đông", [("07:10", "VP1002"), ("09:00", "VP1005")]),
            ("Long Biên", [("06:55", "VP1003"), ("08:40", "VP1006"), ("11:30", "VP1008")])]


def check_time(text):
    """Có sẵn. Giờ dạng HH:MM từ 06:00 đến 21:00; sai thì ValueError."""
    t = text.strip()
    if not (len(t) == 5 and t[2] == ":" and t[:2].isdigit() and t[3:].isdigit()) or int(t[3:]) > 59 \
            or not "06:00" <= t <= "21:00":
        raise ValueError("Giờ phải có dạng HH:MM từ 06:00 đến 21:00")
    return t


def add_parcel(offices, office_text, code, time_text):
    """Thêm bưu phẩm vào cuối bưu cục thứ office_text (đếm từ 1); trả (mã, tên bưu cục).

    Kiểm tra theo thứ tự: số bưu cục, mã (VP và 4 chữ số, không trùng ở mọi bưu cục), giờ, giờ không sớm hơn bưu phẩm cuối.
    """
    so_buu_cuc = len(offices)
    chuoi_buu_cuc = str(office_text).strip()
    if not chuoi_buu_cuc.isdigit() or not (1 <= int(chuoi_buu_cuc) <= so_buu_cuc):
        raise ValueError(f"Bưu cục phải từ 1 đến {so_buu_cuc}")
    vi_tri = int(chuoi_buu_cuc) - 1

    ma_chuan = str(code).strip().upper()
    if not (len(ma_chuan) == 6 and ma_chuan.startswith("VP") and ma_chuan[2:].isdigit()):
        raise ValueError("Mã bưu phẩm phải có dạng VP và 4 chữ số")

    for _, ds_buu_pham in offices:
        for _, ma_da_co in ds_buu_pham:
            if ma_da_co == ma_chuan:
                raise ValueError(f"Mã bưu phẩm đã có: {ma_chuan}")

    gio_chuan = check_time(str(time_text))

    ten_buu_cuc, ds_buu_pham = offices[vi_tri]
    if ds_buu_pham:
        gio_cuoi = ds_buu_pham[-1][0]
        if gio_chuan < gio_cuoi:
            raise ValueError(
                f"Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục ({gio_cuoi})"
            )

    ds_buu_pham.append((gio_chuan, ma_chuan))
    return ma_chuan, ten_buu_cuc


def merge_two(left, right):
    """Trộn hai list đã xếp theo giờ thành list MỚI; cùng giờ lấy left trước; trả (list, số phép so sánh)."""
    ket_qua = []
    i = 0
    j = 0
    so_so_sanh = 0
    dai_trai = len(left)
    dai_phai = len(right)

    while i < dai_trai and j < dai_phai:
        so_so_sanh += 1
        if left[i][0] <= right[j][0]:
            ket_qua.append(left[i])
            i += 1
        else:
            ket_qua.append(right[j])
            j += 1

    if i < dai_trai:
        ket_qua.extend(left[i:])
    if j < dai_phai:
        ket_qua.extend(right[j:])

    return ket_qua, so_so_sanh


def merge_all(offices):
    """Bảng kê chung: trộn lần lượt từng bưu cục vào kết quả (bắt đầu từ list rỗng); trả (list MỚI, tổng số phép so sánh).

    Cùng giờ thì bưu phẩm của bưu cục đứng trước trong danh sách đi trước. Không sửa dữ liệu bưu cục.
    """
    ket_qua = []
    tong_so_sanh = 0
    for _, ds_buu_pham in offices:
        ket_qua, so_sanh_buoc = merge_two(ket_qua, ds_buu_pham)
        tong_so_sanh += so_sanh_buoc
    return ket_qua, tong_so_sanh


def in_window(offices, start_text, end_text):
    """Các bưu phẩm của bảng kê chung có giờ nhận từ start đến end (tính cả hai đầu)."""
    gio_bat_dau = check_time(str(start_text))
    gio_ket_thuc = check_time(str(end_text))
    if gio_bat_dau > gio_ket_thuc:
        raise ValueError("Giờ bắt đầu không được muộn hơn giờ kết thúc")

    bang_ke, _ = merge_all(offices)
    return [buu_pham for buu_pham in bang_ke if gio_bat_dau <= buu_pham[0] <= gio_ket_thuc]
