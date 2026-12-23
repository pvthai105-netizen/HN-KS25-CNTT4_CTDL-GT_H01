"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    hang = LinkedQueue()

    hang.enqueue("DG01")
    hang.enqueue("DG02")
    hang.enqueue("DG03")

    assert hang.roi_hang("DG03") is True

    hang.enqueue("DG04")

    assert hang.dequeue() == "DG01"
    assert hang.dequeue() == "DG02"
    assert hang.dequeue() == "DG04"


def test_roi_don_giat_dau_hang():
    hang = LinkedQueue()

    hang.enqueue("DG01")
    hang.enqueue("DG02")

    assert hang.roi_hang("DG01") is True

    assert hang.dequeue() == "DG02"