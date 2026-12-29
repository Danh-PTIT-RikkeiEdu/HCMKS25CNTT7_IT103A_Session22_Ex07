"""Chương trình menu dòng lệnh đếm cách ghép sản phẩm theo mã giảm giá Sendo. Chạy: python main.py"""
from dem_cach_ghep import make_prices, check_voucher, choose, count_many, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SENDO - ĐẾM CÁCH DÙNG HẾT MÃ GIẢM GIÁ =====")
    print("1. Xem giá sản phẩm")
    print("2. Chọn giải pháp")
    print("3. Đếm cho một mã giảm giá")
    print("4. Đếm cho nhiều mã")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    prices = make_prices()
    current = "2"
    count_fn = choose(current)

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()
        match choice:
            case "1":
                price_strs = []
                for i in range(len(prices)):
                    price_strs.append(str(prices[i]))
                print("Giá (nghìn đồng):", ", ".join(price_strs))
                print(f"Có {len(prices)} sản phẩm")
            case "2":
                print("1. Thử mọi cặp")
                print("2. Dùng bảng băm")
                w = input("Chọn giải pháp (1-2): ")
                try:
                    fn = choose(w)
                    count_fn = fn
                    current = w.strip()
                    print("Đang dùng giải pháp " + current)
                except ValueError as e:
                    print("Lỗi:", e)
            case "3":
                t = input("Mã giảm giá (nghìn đồng): ")
                try:
                    voucher = check_voucher(t)
                    c = count_fn(prices, voucher)
                    print(f"Mã {voucher}: {c} cách ghép")
                except ValueError as e:
                    print("Lỗi:", e)
            case "4":
                t = input("Các mã giảm giá (cách nhau bởi ;): ")
                try:
                    rows = count_many(count_fn, prices, t)
                    for i in range(len(rows)):
                        print(f"Mã {rows[i][0]}: {rows[i][1]} cách ghép")
                except ValueError as e:
                    print("Lỗi:", e)
            case "5":
                rows = benchmark()
                print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
                for i in range(len(rows)):
                    r = rows[i]
                    print(f"n={r[0]} | {round(r[1], 2)} | {round(r[2], 2)}")
            case "6":
                print("Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
