"""Nghiệp vụ kiểm tra mã voucher phát trùng trong một đợt khuyến mãi của Lazada.

Mỗi voucher là một list: [mã voucher, giá trị (nghìn đồng)]. Voucher được phát từ nhiều máy chủ nên một mã có thể bị phát nhiều lần.
"""
import timeit

SAMPLE_VOUCHERS = [
    ["LZ8K2Q1A", 50], ["LZ3M9P0B", 20], ["LZ8K2Q1A", 50], ["LZ7T4R2C", 100],
    ["LZ3M9P0B", 20], ["LZ1X5W6D", 10], ["LZ8K2Q1A", 50],
]
VALUES = (10, 20, 50, 100)


def make_vouchers():
    """Có sẵn. Trả về bản sao lô voucher mẫu."""
    return [v[:] for v in SAMPLE_VOUCHERS]


def make_big_vouchers(n):
    """Có sẵn. Lô giả lập n voucher, khoảng 1% số mã bị phát trùng."""
    return [[f"LZ{(k * 7919) % (n - n // 100):06d}", 10] for k in range(n)]


def issue(vouchers, code_text, value_text):
    """Phát thêm một voucher vào cuối lô (mã trùng vẫn được phát), trả về voucher. Lỗi (lô giữ nguyên):
    "Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ", "Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)"."""
    # Chuẩn hóa và kiểm tra mã voucher
    code = str(code_text).strip().upper()
    if len(code) != 8 or not code.startswith("LZ") or not (code.isascii() and code.isalnum()):
        raise ValueError("Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ")

    # Chuẩn hóa và kiểm tra giá trị voucher
    raw_val = str(value_text).strip()
    if not raw_val.isdigit():
        raise ValueError("Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)")

    val = int(raw_val)
    if val not in (10, 20, 50, 100):
        raise ValueError("Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)")

    # Thêm vào cuối lô và trả về
    new_voucher = [code, val]
    vouchers.append(new_voucher)
    return new_voucher

def total_value(vouchers):
    """Tổng giá trị lô (nghìn đồng)."""
    total = 0
    for item in vouchers:
        total = total + item[1]

    return total


def find_duplicates_v1(vouchers):
    """Giải pháp 1. List bộ (mã, số lần xuất hiện) của các mã xuất hiện từ 2 lần, xếp tăng dần theo mã;
    không làm đổi vouchers."""
    checked = []
    duplicates = []

    for item in vouchers:
        code = item[0]
        if code not in checked:
            checked.append(code)
            count = 0

            # # Quét lại toàn bộ lô để đếm số lần xuất hiện của code
            for other in vouchers:
                if other[0] == code:
                    count += 1

            if count >= 2:
                duplicates.append((code, count))

    duplicates.sort()
    return duplicates


def find_duplicates_v2(vouchers):
    """Giải pháp 2: cùng đầu ra với giải pháp 1, cách làm khác và nhanh hơn rõ rệt khi lô lớn."""
    counts = {}

    # Duyệt đúng 1 vòng qua lô để thống kê tần suất
    for item in vouchers:
        code = item[0]
        if code in counts:
            counts[code] = counts[code] + 1
        else:
            counts[code] = 1

    # Pha 2: Lọc các mã có tần suất từ 2 trở lên
    duplicates = []
    for code, cnt in counts.items():
        if cnt >= 2:
            duplicates.append((code, cnt))

    duplicates.sort()
    return duplicates

def benchmark(sizes, number=1):
    """Với từng n trong sizes, trên make_big_vouchers(n): đo bằng timeit một lần mỗi giải pháp (ms).
    Trả về list bộ (n, ms giải pháp 1, ms giải pháp 2)."""
    result = []

    for n in sizes:
        data = make_big_vouchers(n)

        sec_v1 = timeit.timeit(lambda: find_duplicates_v1(data), number=number)
        ms_v1 = (sec_v1 / number) * 1000

        sec_v2 = timeit.timeit(lambda: find_duplicates_v2(data), number=number)
        ms_v2 = (sec_v2 / number) * 1000

        result.append((n, ms_v1, ms_v2))

    return result