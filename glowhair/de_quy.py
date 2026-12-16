"""Mục 4.5: các hàm đệ quy. Không dùng vòng lặp for/while, comprehension, map(), reduce(), sum()."""


def tong_tien(ds_tien):
    """Tổng tiền dịch vụ (nghìn đồng) trong list ds_tien, tính bằng đệ quy.
    Ví dụ: tong_tien([120, 80, 50]) trả 250; tong_tien([]) trả 0."""
    # HOAN_THIEN
    pass


def la_doi_xung(ma):
    """Mã khuyến mãi đối xứng: đọc xuôi và đọc ngược giống nhau thì trả True, ngược lại trả False.
    Ví dụ: la_doi_xung("GLG") trả True; la_doi_xung("GL") trả False."""
    # SUA_LOI
    if len(ma) == 1:
        return True
    if ma[0] != ma[-1]:
        return False
    return la_doi_xung(ma[1:-1])
