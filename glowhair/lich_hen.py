"""Mục 4.3 và 4.4: danh sách lịch hẹn trong ngày, có nút Hoàn tác và Làm lại."""


class ArrayStack:
    """Ngăn xếp cài bằng list (thêm, lấy ở cuối list)."""

    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)

    def clear(self):
        self._items.clear()


class LichHen:
    def __init__(self):
        self.ds_hen = []
        self._lich_su = ArrayStack()
        self._lam_lai = ArrayStack()

    def dat_hen(self, ma_khach):
        """Thêm mã khách vào cuối danh sách và ghi nhận thao tác đặt."""
        self.ds_hen.append(ma_khach)
        self._lich_su.push(("dat", ma_khach))
        self._lam_lai.clear()

    def huy_hen(self, ma_khach):
        """Huỷ lần xuất hiện đầu tiên của mã khách. Không có thì trả False."""
        if ma_khach not in self.ds_hen:
            return False

        vi_tri = self.ds_hen.index(ma_khach)
        self.ds_hen.pop(vi_tri)
        self._lich_su.push(("huy", ma_khach, vi_tri))
        self._lam_lai.clear()
        return True

    def hoan_tac(self):
        """Hoàn tác thao tác gần nhất, đưa thao tác đó vào ngăn làm lại."""
        if self._lich_su.is_empty():
            return None

        thao_tac = self._lich_su.pop()
        loai = thao_tac[0]
        ma_khach = thao_tac[1]

        if loai == "dat":
            self.ds_hen.pop()
        else:
            vi_tri = thao_tac[2]
            self.ds_hen.insert(vi_tri, ma_khach)

        self._lam_lai.push(thao_tac)
        return ma_khach

    def lam_lai(self):
        """Làm lại thao tác vừa hoàn tác, không gọi dat_hen hoặc huy_hen."""
        if self._lam_lai.is_empty():
            return None

        thao_tac = self._lam_lai.pop()
        loai = thao_tac[0]
        ma_khach = thao_tac[1]

        if loai == "dat":
            self.ds_hen.append(ma_khach)
        else:
            vi_tri = thao_tac[2]
            self.ds_hen.insert(vi_tri, ma_khach)

        self._lich_su.push(thao_tac)
        return ma_khach
