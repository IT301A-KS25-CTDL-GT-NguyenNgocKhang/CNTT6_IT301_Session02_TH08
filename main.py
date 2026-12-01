"""Chương trình menu dòng lệnh kiểm tra voucher Lazada. Chạy: python main.py"""
from voucher import make_vouchers, issue, total_value, find_duplicates_v1, find_duplicates_v2, benchmark

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LAZADA - KIỂM TRA VOUCHER ĐỢT 11.11 =====")
    print("1. Xem lô voucher")
    print("2. Phát thêm voucher")
    print("3. Kiểm tra mã trùng")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def view_menu(vouchers):
    """Chức năng 1, menu phụ: 1 toàn bộ kèm tổng giá trị; 2 k voucher phát gần nhất (mới nhất trước)."""
    if not vouchers:
        print("Lô voucher đang trống.")
        return

    print("1. Xem toàn bộ lô")
    print("2. Xem k voucher gần nhất")
    sub_choice = input("Chọn: ").strip()

    if sub_choice == "1":
        for stt, item in enumerate(vouchers, start=1):
            print(f"{stt}. {item[0]} | {item[1]}k")
        total = total_value(vouchers)
        print(f"Tổng: {len(vouchers)} voucher, giá trị {total}k")

    elif sub_choice == "2":
        raw_k = input("Nhập k: ").strip()
        try:
            k = int(raw_k)
            if k <= 0:
                raise ValueError
        except ValueError:
            print("Lỗi: Số voucher phải là số nguyên dương")
            return

        recent_list = list(reversed(vouchers[-k:]))
        for item in recent_list:
            print(f"{item[0]} | {item[1]}k")

    else:
        print("Lựa chọn không hợp lệ.")


def duplicate_menu(vouchers):
    """Chức năng 3, menu phụ: chọn giải pháp; in "Mã trùng: <mã> (<k> lần), ..." hoặc "Không có mã trùng."."""
    print("1. Giải pháp 1")
    print("2. Giải pháp 2")
    sub_choice = input("Chọn: ").strip()

    if sub_choice == "1":
        dups = find_duplicates_v1(vouchers)
    elif sub_choice == "2":
        dups = find_duplicates_v2(vouchers)
    else:
        print("Lựa chọn không hợp lệ.")
        return

    if not dups:
        print("Không có mã trùng.")
    else:
        parts = [f"{code} ({count} lần)" for code, count in dups]
        print("Mã trùng: " + ", ".join(parts))


def benchmark_menu():
    """Chức năng 4: in bảng thời gian hai giải pháp với n = 1.000, 2.000, 4.000."""
    results = benchmark(SIZES)
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    for n, ms_v1, ms_v2 in results:
        print(f"{n} | {ms_v1:.2f} | {ms_v2:.2f}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    vouchers = make_vouchers()

    while True:
        show_menu()
        choice = input("Chọn: ").strip()

        if choice == "1":
            view_menu(vouchers)

        elif choice == "2":
            code_text = input("Mã voucher: ")
            value_text = input("Giá trị: ")
            try:
                item = issue(vouchers, code_text, value_text)
                print(f"Đã phát {item[0]} trị giá {item[1]}k. Lô có {len(vouchers)} voucher.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "3":
            duplicate_menu(vouchers)

        elif choice == "4":
            benchmark_menu()

        elif choice == "5":
            print("Đã khóa lô voucher. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()