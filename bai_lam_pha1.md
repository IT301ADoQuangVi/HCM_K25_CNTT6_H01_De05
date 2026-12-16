# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 05
- **Họ tên:** Đỗ Quang Vĩ
- **Lớp:** CNTT6
- **Link repository:** https://github.com/IT301ADoQuangVi/HCM_K25_CNTT6_H01_De05
- **Hệ điều hành:** Windows
- **Phiên bản Python:** Python 3.14.5

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do |
|---|---|---|
| tim_khach | O(n) | Duyệt lần lượt danh sách cho đến khi tìm thấy khách hoặc hết danh sách. |
| loc_trung | O(n²) | Mỗi khách có thể phải dò toàn bộ danh sách kết quả bằng toán tử in. |
| goi_het | O(n²) | pop(0) phải dịch chuyển các phần tử còn lại sau mỗi lần lấy khách. |

## 4.2. Hàng khách chờ cắt tóc

- [x] enqueue
- [x] dequeue (gồm hàng rỗng và lấy phần tử cuối cùng)
- [x] size

## 4.3. Lịch hẹn có nút Hoàn tác

- [x] huy_hen
- [x] hoan_tac

## 4.4. Nút Làm lại

- [x] hoan_tac đẩy thao tác vào _lam_lai
- [x] lam_lai
- [x] dat_hen, huy_hen xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

### a) Hàm tong_tien

Hàm dùng trường hợp cơ sở khi danh sách rỗng, trả về 0. Nếu danh sách còn phần tử, lấy phần tử đầu cộng với kết quả đệ quy của phần còn lại.

### b) Mã làm hàm la_doi_xung lỗi

```python
if len(ma) == 1:
    return True
if ma[0] != ma[-1]:
    return False
return la_doi_xung(ma[1:-1])
```

### Tên lỗi Python báo

Không có thông báo lỗi Python cụ thể nếu đầu vào là chuỗi rỗng; hàm trả về None do thiếu trường hợp cơ sở cho chuỗi rỗng. Đây là lỗi logic.

### Nguyên nhân

Hàm chỉ xử lý chuỗi có độ dài 1. Khi chuỗi có độ dài 0, hàm không trả về kết quả True/False. Cần dùng điều kiện `len(ma) <= 1`.
