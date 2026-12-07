"""Tìm khung giờ cao điểm của một quận cho đội tài xế GrabBike."""


def busiest_window_v1(trips, k):
    """Bộ (giờ bắt đầu, tổng số chuyến) của k giờ liên tiếp có nhiều chuyến nhất; bằng nhau lấy khung sớm nhất; k <= 0 hoặc k > len(trips) trả None."""
    # Giải pháp 1 (vét cạn): với mỗi giờ bắt đầu, cộng lại đủ k phần tử -> thời gian O(n * k), bộ nhớ phụ O(1)
    if k <= 0 or k > len(trips):
        return None
    best_start = 0
    best_sum = None
    for start in range(len(trips) - k + 1):
        window_sum = 0
        for offset in range(k):
            window_sum += trips[start + offset]
        # Dùng dấu > (không dùng >=) để ưu tiên khung giờ sớm hơn khi bằng nhau
        if best_sum is None or window_sum > best_sum:
            best_sum = window_sum
            best_start = start
    return (best_start, best_sum)


def busiest_window_v2(trips, k):
    """Cùng kết quả với busiest_window_v1, cài theo giải pháp thứ hai."""
    # Giải pháp 2 (cửa sổ trượt - Sliding Window): cập nhật tổng bằng cộng phần tử mới, trừ phần tử cũ -> O(n) thời gian, O(1) bộ nhớ phụ
    if k <= 0 or k > len(trips):
        return None
    window_sum = 0
    for i in range(k):
        window_sum += trips[i]
    best_sum = window_sum
    best_start = 0
    for start in range(1, len(trips) - k + 1):
        window_sum += trips[start + k - 1] - trips[start - 1]
        if window_sum > best_sum:
            best_sum = window_sum
            best_start = start
    return (best_start, best_sum)


def window_message(trips, k):
    """Thông báo cho đội tài xế, dùng giải pháp đã chọn."""
    if k <= 0:
        return "Độ dài khung giờ phải lớn hơn 0."
    result = busiest_window_v2(trips, k)
    if result is None:
        return f"Chưa đủ dữ liệu: cần ít nhất {k} giờ."
    start, total = result
    end = start + k - 1
    return f"Cao điểm {k} giờ: từ giờ thứ {start} đến giờ thứ {end}, {total} chuyến."


if __name__ == "__main__":
    day = [12, 8, 5, 4, 6, 20, 45, 60, 38, 25, 30, 41, 50, 33, 28, 31, 47, 66, 58, 40, 27, 22, 18, 15]
    print(window_message(day, 3))
    print(window_message(day, 1))
    print(window_message([5, 9, 9, 5], 2))
    print(window_message(day[:2], 3))
    print(window_message(day, 0))
    year = [(h * 37) % 101 for h in range(24 * 365 * 20)]
    print(window_message(year, 1000))