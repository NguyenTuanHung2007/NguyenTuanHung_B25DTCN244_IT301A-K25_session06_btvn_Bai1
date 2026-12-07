"""Kiểm thử tự động cho KitchenQueue (8 test theo các yêu cầu và 5 bẫy dữ liệu)."""
import inspect
import time

from hang_cho_vong import KitchenQueue


def test_invalid_capacity():
    """Sức chứa không phải số nguyên dương phải báo ValueError."""
    for bad in (0, -5, 2.5, "3", True):
        try:
            KitchenQueue(bad)
        except ValueError as error:
            assert str(error) == "Sức chứa phải là số nguyên dương"
        else:
            raise AssertionError(f"Phải báo ValueError với capacity={bad!r}")


def test_empty_and_full():
    """Bẫy 1: hàng 2 chỗ — thêm đơn thứ 3 trả False; lấy khi rỗng trả None."""
    q = KitchenQueue(2)
    assert q.dequeue() is None
    assert q.peek() is None
    assert q.size() == 0
    assert not q.is_full()

    assert q.enqueue("GF1") is True
    assert q.enqueue("GF2") is True
    assert q.is_full() is True
    assert q.enqueue("GF3") is False
    assert q.to_list() == ["GF1", "GF2"]


def test_wrap_around():
    """Bẫy 2: chỗ trống ở đầu vùng lưu trữ — các đơn mới ghi vào đầu _data theo vòng."""
    q = KitchenQueue(3)
    for code in ("GF1", "GF2", "GF3"):
        assert q.enqueue(code) is True

    assert q.dequeue() == "GF1"
    assert q.dequeue() == "GF2"
    assert q.enqueue("GF4") is True
    assert q.enqueue("GF5") is True

    assert q._data == ["GF4", "GF5", "GF3"]
    assert q.to_list() == ["GF3", "GF4", "GF5"]


def test_capacity_one():
    """Bẫy 3: hàng 1 chỗ — thêm, lấy xen kẽ nhiều lần vẫn đúng."""
    q = KitchenQueue(1)
    for k in range(5):
        assert q.enqueue(f"A{k}") is True
        assert q.is_full() is True
        assert q.enqueue("EXTRA") is False
        assert q.peek() == f"A{k}"
        assert q.dequeue() == f"A{k}"
        assert q.size() == 0


def test_no_leftover_references():
    """Bẫy 4: sau khi lấy hết đơn, mọi ô trong _data là None."""
    q = KitchenQueue(3)
    for code in ("GF1", "GF2", "GF3"):
        q.enqueue(code)
    q.dequeue()
    q.enqueue("GF4")
    while q.size() > 0:
        q.dequeue()
    assert q._data == [None, None, None]


def test_no_list_mutation_methods():
    """Bẫy 5: không dùng pop, insert, append, remove, del trên vùng lưu trữ."""
    for name in ("enqueue", "dequeue", "peek", "size", "is_full"):
        src = inspect.getsource(getattr(KitchenQueue, name))
        for forbidden in (".pop(", ".insert(", ".append(", ".remove(", "del "):
            assert forbidden not in src, f"{name} không được dùng {forbidden}"


def test_performance_200k():
    """Bẫy 5: 200.000 lượt thêm và lấy phải xong trong 1 giây."""
    q = KitchenQueue(50)
    served = 0
    start = time.perf_counter()
    for k in range(200000):
        q.enqueue(f"GF{k}")
        if q.size() > 40:
            q.dequeue()
            served += 1
    elapsed = time.perf_counter() - start
    assert elapsed < 1.0
    assert served == 199960
    assert q.size() == 40
    assert q.peek() == "GF199960"


def test_fifo_order_and_peek():
    """Kiểm tra peek không xóa phần tử và thứ tự FIFO sau nhiều lần quay vòng."""
    q = KitchenQueue(4)
    q.enqueue("GF1")
    q.enqueue("GF2")
    assert q.peek() == "GF1"
    assert q.size() == 2
    assert q.dequeue() == "GF1"
    q.enqueue("GF3")
    q.enqueue("GF4")
    q.enqueue("GF5")
    assert q.to_list() == ["GF2", "GF3", "GF4", "GF5"]


if __name__ == "__main__":
    tests = [
        test_invalid_capacity,
        test_empty_and_full,
        test_wrap_around,
        test_capacity_one,
        test_no_leftover_references,
        test_no_list_mutation_methods,
        test_performance_200k,
        test_fifo_order_and_peek,
    ]
    for fn in tests:
        fn()
        print("ĐẠT |", fn.__name__)
    print(f"Kết quả: {len(tests)}/{len(tests)} test đạt")
