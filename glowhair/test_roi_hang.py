"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue."""
from hang_doi import LinkedQueue


def test_roi_khach_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("KH-111")
    q.enqueue("KH-222")
    q.enqueue("KH-333")

    assert q.roi_hang("KH-333") is True
    assert q.to_list() == ["KH-111", "KH-222"]
    assert q.size() == 2
    assert q.tail.value == "KH-222"

    q.enqueue("KH-444")
    assert q.to_list() == ["KH-111", "KH-222", "KH-444"]


def test_roi_khach_dau_hang():
    q = LinkedQueue()
    q.enqueue("KH-111")
    q.enqueue("KH-222")

    assert q.roi_hang("KH-111") is True
    assert q.to_list() == ["KH-222"]
    assert q.size() == 1
    assert q.head.value == "KH-222"

    assert q.roi_hang("KH-999") is False
    assert q.to_list() == ["KH-222"]
