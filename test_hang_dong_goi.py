import pytest

from hang_dong_goi import PackingQueue


def make(*codes):
    q = PackingQueue()
    for c in codes:
        q.enqueue(c)
    return q


def test_fifo_ba_don_va_peek():
    q = make("TK101", "TK102", "TK103")
    assert q.peek() == "TK101" and q.size() == 3
    assert [q.dequeue(), q.dequeue(), q.dequeue()] == ["TK101", "TK102", "TK103"]


def test_lay_het_thi_head_tail_ve_none():
    q = make("TK101")
    assert q.dequeue() == "TK101"
    assert q.head is None and q.tail is None and q.size() == 0


def test_them_lai_sau_khi_rong():
    q = make("TK101", "TK102")
    q.dequeue()
    q.dequeue()
    q.enqueue("TK104")
    q.enqueue("TK105")
    assert q.peek() == "TK104" and q.size() == 2
    assert [q.dequeue(), q.dequeue()] == ["TK104", "TK105"] and q.size() == 0


def test_rong_va_xen_ke():
    q = PackingQueue()
    with pytest.raises(IndexError, match="hàng đợi rỗng"):
        q.peek()
    with pytest.raises(IndexError, match="hàng đợi rỗng"):
        q.dequeue()
    q.enqueue("A")
    q.enqueue("B")
    assert q.dequeue() == "A"
    q.enqueue("C")
    assert q.peek() == "B" and q.tail.value == "C"
    assert [q.dequeue(), q.dequeue()] == ["B", "C"]
