"""Mục 4.1: các hàm có sẵn của hệ thống salon GlowHair. Không sửa file này.

Mỗi khách là một dict, ví dụ {"ma_khach": "KH-305", "dich_vu": "Uốn", "thoi_gian": 45}.
n là số khách trong danh sách.
"""


def tim_khach(ds_khach, ma_khach):
    """Trả về chỉ số của khách có mã khách ma_khach, không có thì trả None."""
    for i in range(len(ds_khach)):
        if ds_khach[i]["ma_khach"] == ma_khach:
            return i
    return None


def loc_trung(ds_khach):
    """Trả về list mã khách, bỏ các mã khách bị ghi trùng, giữ thứ tự lần xuất hiện đầu tiên."""
    ket_qua = []
    for khach in ds_khach:
        if khach["ma_khach"] not in ket_qua:
            ket_qua.append(khach["ma_khach"])
    return ket_qua


def goi_het(ds_cho):
    """Gọi lần lượt từng khách ở đầu danh sách chờ vào ghế cắt cho đến khi hết khách."""
    da_goi = []
    while len(ds_cho) > 0:
        khach = ds_cho.pop(0)
        da_goi.append(khach["ma_khach"])
    return da_goi
