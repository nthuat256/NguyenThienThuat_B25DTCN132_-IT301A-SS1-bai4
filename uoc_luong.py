"""Ước lượng thời gian chạy báo cáo đêm của Shopee từ độ phức tạp."""

SUPPORTED = ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n^2)"]


def normalize(complexity):
    """Chuẩn hóa cách viết độ phức tạp; không hỗ trợ thì trả về None."""
    if not isinstance(complexity, str):
        return None

    normalized = "".join(complexity.split()).lower()
    normalized = normalized.replace("²", "^2")

    supported_map = {
        "o(1)": "O(1)",
        "o(logn)": "O(log n)",
        "o(n)": "O(n)",
        "o(nlogn)": "O(n log n)",
        "o(n^2)": "O(n^2)"
    }
    return supported_map.get(normalized)


def halvings(n):
    """Có sẵn: trả về số lần chia đôi n (lấy phần nguyên) cho đến khi còn 1, như bài đọc Lesson 02."""
    count = 0
    while n > 1:                  # mỗi lượt n giảm một nửa: O(log n) lượt
        n = n // 2
        count += 1
    return count


def estimate_steps(complexity, n):
    """Trả về số bước ước lượng (ít nhất 1), hoặc None nếu đầu vào không hợp lệ."""
    normalized = normalize(complexity)
    if normalized is None or n <= 0:
        return None

    if normalized == "O(1)":
        steps = 1
    elif normalized == "O(log n)":
        steps = halvings(n)
    elif normalized == "O(n)":
        steps = n
    elif normalized == "O(n log n)":
        steps = n * halvings(n)
    else:
        steps = n * n

    # Kể cả n = 1, một báo cáo hợp lệ vẫn cần ít nhất một bước.
    return max(1, steps)


def growth_ratio(complexity, n1, n2):
    """Trả về tỉ lệ số bước khi n tăng, làm tròn một chữ số thập phân."""
    steps1 = estimate_steps(complexity, n1)
    steps2 = estimate_steps(complexity, n2)
    if steps1 is None or steps2 is None:
        return None
    return round(steps2 / steps1, 1)


def fits_window(complexity, n, steps_per_second, seconds):
    """Thông báo báo cáo có chạy kịp trong khung giờ cho phép hay không."""
    normalized = normalize(complexity)
    if normalized is None:
        original = complexity.strip() if isinstance(complexity, str) else str(complexity)
        return "Không hỗ trợ độ phức tạp " + original + "."
    if n <= 0:
        return "Số lượng dữ liệu phải lớn hơn 0."

    needed = estimate_steps(normalized, n)
    allowed = steps_per_second * seconds
    if needed <= allowed:
        return "Kịp: cần khoảng " + str(needed) + " bước, khung giờ cho phép " + str(allowed) + " bước."
    return "Không kịp: cần khoảng " + str(needed) + " bước, vượt " + str(needed - allowed) + " bước."


if __name__ == "__main__":
    for c in SUPPORTED:
        print(f"{c:10s} n = 1.000.000:", estimate_steps(c, 1000000))
    print("Tăng khi n từ 1.000 lên 10.000, O(n^2):", growth_ratio("O(n^2)", 1000, 10000))
    print("Tăng khi n từ 1.000 lên 10.000, O(log n):", growth_ratio("o(log N)", 1000, 10000))
    print("O(n log n) với n = 1:", estimate_steps("O(n log n)", 1))
    print(fits_window("O(n log n)", 2000000, 10000000, 7200))
    print(fits_window("O(n²)", 2000000, 10000000, 7200))
    print(fits_window("O(2^n)", 50, 10000000, 7200))
    print(fits_window("O(n)", 0, 10000000, 7200))
