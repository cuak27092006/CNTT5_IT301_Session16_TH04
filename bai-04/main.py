from len_may_bay import (
    board_passengers,
    check_in,
    make_passengers,
    sort_insertion,
)


def print_menu():
    print("===== VIETJET AIR - THỨ TỰ LÊN MÁY BAY =====")
    print("1. Xem thứ tự lên máy bay")
    print("2. Check-in hành khách")
    print("3. Mời khách lên máy bay")
    print("4. Thoát")


def main():
    passengers = make_passengers()

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            ordered = sort_insertion(passengers)
            if not ordered:
                print("Không còn khách chờ")
            else:
                for i, (code, group, seat) in enumerate(ordered, start=1):
                    print(f"{i}. {code} | {group} | ghế {seat}")
        elif choice == "2":
            code = input("Mã vé: ")
            group = input("Nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): ")
            seat = input("Ghế: ")
            ok, msg = check_in(passengers, code, group, seat)
            print(msg if ok else f"Lỗi: {msg}")
        elif choice == "3":
            k = input("Số khách cần mời: ")
            ok, msg = board_passengers(passengers, k)
            print(msg if ok else f"Lỗi: {msg}")
        elif choice == "4":
            break
        else:
            print("Lỗi: Vui lòng chọn từ 1 đến 4")

        print()
        print("[menu chính]")


if __name__ == "__main__":
    main()