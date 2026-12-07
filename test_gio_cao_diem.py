"""Kiểm thử tự động cho gio_cao_diem.py (7 test phủ đủ 5 bẫy dữ liệu)."""
import inspect
import random
import time

from gio_cao_diem import busiest_window_v1, busiest_window_v2, window_message

DAY = [12, 8, 5, 4, 6, 20, 45, 60, 38, 25, 30, 41, 50, 33, 28, 31, 47, 66, 58, 40, 27, 22, 18, 15]


def test_sample_day():
    """Kiểm tra ví dụ 24 giờ ở mục 1 trên cả hai hàm."""
    for fn in (busiest_window_v1, busiest_window_v2):
        assert fn(DAY, 3) == (16, 171)
        assert fn(DAY, 1) == (17, 66)


def test_tie_earliest():
    """Bẫy 1: hai khung bằng nhau chọn khung sớm hơn."""
    for fn in (busiest_window_v1, busiest_window_v2):
        assert fn([5, 9, 9, 5], 2) == (1, 18)


def test_k_equals_len():
    """Bẫy 2: k bằng số giờ -> khung duy nhất bắt đầu ở giờ 0."""
    for fn in (busiest_window_v1, busiest_window_v2):
        assert fn([3, 1, 4, 1], 4) == (0, 9)


def test_invalid_k_and_empty():
    """Bẫy 3: k <= 0, k > len(trips), dữ liệu rỗng."""
    for fn in (busiest_window_v1, busiest_window_v2):
        assert fn(DAY, 0) is None
        assert fn(DAY, -2) is None
        assert fn(DAY[:2], 3) is None
        assert fn([], 1) is None
    assert window_message(DAY, 0) == "Độ dài khung giờ phải lớn hơn 0."
    assert window_message(DAY[:2], 3) == "Chưa đủ dữ liệu: cần ít nhất 3 giờ."


def test_no_mutation_and_random_match():
    """Bẫy 4: không sửa list đầu vào; hai giải pháp khớp nhau trên dữ liệu ngẫu nhiên."""
    original = DAY[:]
    busiest_window_v1(original, 3)
    busiest_window_v2(original, 3)
    assert original == DAY

    rng = random.Random(42)
    for _ in range(50):
        arr = [rng.randint(0, 100) for _ in range(rng.randint(0, 30))]
        k = rng.randint(-1, 32)
        assert busiest_window_v1(arr, k) == busiest_window_v2(arr, k)


def test_v2_no_sum_slice():
    """Giải pháp thứ hai không dùng sum() trên lát cắt."""
    src = inspect.getsource(busiest_window_v2)
    assert "sum(" not in src


def test_20_years_fast():
    """Bẫy 5: 175.200 giờ, khung 1.000 giờ hoàn thành trong 2 giây."""
    year = [(h * 37) % 101 for h in range(24 * 365 * 20)]
    start = time.perf_counter()
    msg = window_message(year, 1000)
    elapsed = time.perf_counter() - start
    assert elapsed < 2.0
    assert msg == "Cao điểm 1000 giờ: từ giờ thứ 8 đến giờ thứ 1007, 50080 chuyến."


if __name__ == "__main__":
    tests = [
        test_sample_day,
        test_tie_earliest,
        test_k_equals_len,
        test_invalid_k_and_empty,
        test_no_mutation_and_random_match,
        test_v2_no_sum_slice,
        test_20_years_fast,
    ]
    for fn in tests:
        fn()
        print("ĐẠT |", fn.__name__)
    print(f"Kết quả: {len(tests)}/{len(tests)} test đạt")
