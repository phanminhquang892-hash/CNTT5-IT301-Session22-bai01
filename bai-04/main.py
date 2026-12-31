"""Chương trình menu dòng lệnh nhập lô mã đơn Ahamove. Chạy: python main.py"""
from nhap_lo import make_stock, parse_batch, first_duplicate, import_batch, position_of, normalize


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - NHẬP LÔ MÃ ĐƠN =====")
    print("1. Xem các mã đã nhập")
    print("2. Kiểm tra lô")
    print("3. Nhập lô")
    print("4. Tra một mã")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>". Giữ tập known và từ điển positions song song với list stock."""
    stock = make_stock()
    known = set(stock)
    positions = {code: i + 1 for i, code in enumerate(stock)}
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        try:
            if choice == "1":
                for i, code in enumerate(stock, 1):
                    print(f"{i}. {code}")
                print(f"Có {len(stock)} mã")
            elif choice == "2" or choice == "3":
                codes = parse_batch(input("Các mã (cách nhau bởi dấu phẩy): "))
                if choice == "2":
                    result = first_duplicate(codes)
                    if result is None:
                        print(f"Lô {len(codes)} mã: không có mã lặp")
                    else:
                        i, j = result
                        print(f"Lô {len(codes)} mã: mã thứ {j} lặp lại mã thứ {i} ({codes[j-1]})")
                else:
                    old_size = len(stock)
                    added, skipped = import_batch(stock, known, codes)
                    # Chỉ cập nhật vị trí của mã mới
                    for i in range(old_size, len(stock)):
                        positions[stock[i]] = i + 1
                    print(f"Đã nhập {added} mã, bỏ {len(skipped)} mã trùng")
                    if skipped:
                        print("Mã bị bỏ: " + ", ".join(skipped))
            elif choice == "4":
                code = normalize(input("Mã đơn: "))
                pos = position_of(positions, code)
                if pos is None:
                    print(f"Chưa có mã {code}")
                else:
                    print(f"Mã {code} ở vị trí {pos}")
            elif choice == "5":
                print(f"Hệ thống có {len(stock)} mã. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print("Lỗi: " + str(error))


if __name__ == "__main__":
    main()
