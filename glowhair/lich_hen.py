"""Mục 4.3 và 4.4: danh sách lịch hẹn trong ngày, có nút Hoàn tác và Làm lại."""


class ArrayStack:
    """Có sẵn. Ngăn xếp cài bằng list (thêm, lấy ở cuối list)."""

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


class LichHen:
    def __init__(self):
        self.ds_hen = []              # mã khách theo thứ tự đặt trong lịch hẹn
        self._lich_su = ArrayStack()   # các thao tác đã làm, thao tác gần nhất ở đỉnh
        self._lam_lai = ArrayStack()   # Mục 4.4: các thao tác vừa hoàn tác, chờ làm lại

    def dat_hen(self, ma_khach):
        """Có sẵn phần đặt lịch (làm mẫu cho Mục 4.3): thêm mã khách vào cuối danh sách, ghi ("dat", ma_khach).
        Dòng HOAN_THIEN bên dưới thuộc Mục 4.4: xoá hết các thao tác đang chờ làm lại."""
        self.ds_hen.append(ma_khach)
        self._lich_su.push(("dat", ma_khach))
        self.lam_lai.clear()

    def huy_hen(self, ma_khach):
        """Huỷ lần xuất hiện đầu tiên của ma_khach, ghi ("huy", ma_khach, vi_tri), trả True.
        Không có thì trả False, không ghi gì.
        Mục 4.4: huỷ thành công thì xoá hết các thao tác đang chờ làm lại."""
        if ma_khach not in self.ds_hen :
            return False
        else :
            vi_tri = self.ds_hen.index(ma_khach)
            self._lich_su.push(("huy",ma_khach,vi_tri))
            self.ds_hen.remove(ma_khach)
            self.ds_hen._size -= 1
        self.lam_lai.clear()

    def hoan_tac(self):
        """Bỏ thao tác gần nhất, đưa danh sách về trạng thái trước thao tác đó, trả về mã khách.
        Không có thao tác nào thì trả None.
        Mục 4.4: đẩy bộ thao tác vừa bỏ vào _lam_lai."""
        if self._lich_su.is_empty() :
            return None
        else :
            if self._lich_su.peak[1] == "dat" :
                

    def lam_lai(self):
        """Mục 4.4. Làm lại thao tác ở đỉnh _lam_lai trực tiếp trên ds_hen (không gọi dat_hen, huy_hen),
        đẩy chính bộ đó vào _lich_su một lần, trả về mã khách. _lam_lai rỗng thì trả None."""
        # HOAN_THIEN
        pass
