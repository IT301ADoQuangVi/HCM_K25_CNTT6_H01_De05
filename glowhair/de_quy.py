"""Mục 4.5: các hàm đệ quy. Không dùng vòng lặp for/while, comprehension, map(), reduce(), sum()."""


def tong_tien(ds_tien):
    """Tổng tiền dịch vụ (nghìn đồng) trong list ds_tien, tính bằng đệ quy."""
    if len(ds_tien) == 0:
        return 0
    return ds_tien[0] + tong_tien(ds_tien[1:])


def la_doi_xung(ma):
    """Mã khuyến mãi đọc xuôi và đọc ngược giống nhau thì trả True."""
    if len(ma) <= 1:
        return True
    if ma[0] != ma[-1]:
        return False
    return la_doi_xung(ma[1:-1])
