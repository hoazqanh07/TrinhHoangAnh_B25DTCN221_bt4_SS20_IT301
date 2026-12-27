# Phân tích và thiết kế: bảng kê bưu phẩm Viettel Post

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem các bưu cục | Không có | `<stt>. <tên>: <số lượng> bưu phẩm` | Rỗng: `0 bưu phẩm` |
| 2. Nhận bưu phẩm | `office_text`, `code`, `time_text` (`str`) | `Đã nhận <MÃ> tại bưu cục <Tên>` | Thứ tự lỗi: `Bưu cục phải từ 1 đến <k>` → `Mã bưu phẩm phải có dạng VP và 4 chữ số` → `Mã bưu phẩm đã có: <mã>` → `Giờ phải có dạng HH:MM từ 06:00 đến 21:00` → `Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục (<giờ>)` |
| 3. Xem bảng kê chung | Không có | `show_rows(merged)` và `Tổng <n> bưu phẩm, <c> phép so sánh` | Rỗng: `0` bưu phẩm, `0` phép so sánh; 1 bưu cục trả list mới; không sửa dữ liệu gốc |
| 4. Xem trong khung giờ | `start_text`, `end_text` (`str`) | `show_rows(rows)` (`start <= giờ <= end`) | Không có: `Không có bưu phẩm trong khung giờ này`; sai giờ: `Giờ phải có dạng HH:MM từ 06:00 đến 21:00`; ngược: `Giờ bắt đầu không được muộn hơn giờ kết thúc` |
| 5. Thoát | `"5"` (`str`) | `Đã thoát chương trình.` rồi dừng | Chọn sai: `Lỗi: Vui lòng chọn chức năng từ 1 đến 5` |

## 2. Luồng chương trình

Khởi tạo `offices = make_offices()`, lặp vô hạn:
1. In menu (`show_menu()`) và đọc `choice`.
2. `1`: in tên + số lượng bưu phẩm từng bưu cục.
3. `2`: nhập bưu cục, mã, giờ → gọi `add_parcel` → thành công in `Đã nhận ...`, lỗi in `Lỗi: ...`.
4. `3`: gọi `merge_all` → in `show_rows(merged)` và `Tổng <n> bưu phẩm, <c> phép so sánh`.
5. `4`: nhập giờ đầu/cuối → gọi `in_window` → rỗng báo không có, ngược lại in `show_rows(rows)`, lỗi in `Lỗi: ...`.
6. `5`: thoát vòng lặp; khác `1`–`5`: báo lỗi và lặp lại.

## 3. Trộn lần lượt: giải thuật, lưu đồ, chạy tay

**Giải thuật `merge_all(offices)`:**
1. Khởi tạo `result = []`, `total = 0`.
2. Duyệt từng bưu cục trong `offices`: gọi `result, comps = merge_two(result, parcels)` rồi cộng dồn `total += comps`.
3. Trả về `(result, total)`.

**Lưu đồ:**
- **Bắt đầu** → Khởi tạo `result = []`, `total = 0`.
- Kiểm tra: **Còn bưu cục chưa trộn?**
  - **Có** → Gọi `merge_two(result, parcels)` → Cộng `total += comps` → Quay lại bước kiểm tra.
  - **Không** → Trả về `(result, total)` → **Kết thúc**.

**Chạy tay trên `make_offices()`:**
- Sau Cầu Giấy (`[]` + 3): `[VP1001, VP1004, VP1007]` — **0** phép so sánh.
- Sau Hà Đông (+2): `[VP1001, VP1002, VP1004, VP1005, VP1007]` — +4 → **4** phép so sánh.
- Sau Long Biên (+3): `[VP1003, VP1001, VP1002, VP1004, VP1006, VP1005, VP1007, VP1008]` — +7 → **11** phép so sánh.

## 4. Quy định cùng giờ

`merge_all` trộn tuần tự từ bưu cục 1 đến `k` nên `left` luôn là các bưu cục đứng trước, `right` là bưu cục đứng sau. Điều kiện `left[i][0] <= right[j][0]` trong `merge_two` chọn `left` trước khi bằng giờ, đảm bảo tính ổn định.

## 5. Chi phí khi có k bưu cục

Với `k` bưu cục mỗi bưu cục `m` bưu phẩm, số phần tử chép qua các lần trộn là:
$$m(1 + 2 + \dots + k) = m\frac{k(k+1)}{2} \approx \frac{k^2 m}{2}$$

**Cách tối ưu hơn:** Dùng trộn chia đôi (cặp theo cặp) hoặc min-heap (`heapq`) để giảm chi phí xuống $O(km \log k)$.
