# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 05
- **Họ tên:** Đỗ Quang Vĩ
- **Lớp:** CNTT6
- **Link repository:** https://github.com/IT301ADoQuangVi/HCM_K25_CNTT6_H01_De05
- **Công cụ AI đã dùng:** ChatGPT

## 4.6. Khách rời hàng chờ

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

Hai kiểm thử bao gồm trường hợp khách cuối rời hàng (sau đó thêm khách mới để kiểm tra tail) và khách đầu rời hàng. Mỗi kiểm thử kiểm tra kết quả trả về, thứ tự hàng và số lượng phần tử.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
2 passed
```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("KH-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có KH-111, khách đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng KH-111, KH-222, KH-333; khách cuối rời hàng, sau đó thêm KH-444
   roi_hang trả True; to_list() = ['KH-111', 'KH-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm KH-444: to_list() = ['KH-111', 'KH-222', 'KH-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng KH-111, KH-222; gọi roi_hang("KH-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['KH-111', 'KH-222']; size() = 2; head is None: False; tail is None: False
```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng | |
| TH2. Hàng chỉ có 1 khách, khách đó rời hàng | Đúng | |
| TH3. Khách cuối rời hàng, sau đó thêm 1 khách mới | Đúng | |
| TH4. Mã khách không có trong hàng | Đúng | |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do |
|---|---|---|
| Tìm node có giá trị value | O(n) | Có thể phải duyệt từ head đến hết hàng mới tìm thấy hoặc kết luận không có. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Chỉ cập nhật một vài liên kết next, head hoặc tail. |

Đổi sang danh sách liên kết đôi, độ phức tạp tổng thể không giảm vì vẫn cần O(n) để tìm khách. Danh sách liên kết đôi chỉ giúp thao tác gỡ node thuận tiện hơn khi đã biết node, nhưng bước tìm kiếm vẫn chiếm O(n).
