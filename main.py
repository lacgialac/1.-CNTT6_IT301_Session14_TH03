from the_thanh_vien import (add_points, cancel_card, find_member, make_members,
                            redeem_points, register)

MENU = """===== WINMART - THẺ THÀNH VIÊN =====
1. Tra điểm
2. Đăng ký thành viên
3. Tích điểm theo hóa đơn
4. Đổi điểm
5. Hủy thẻ
6. Thoát"""


def handle(members, choice):
    # Thực hiện một chức năng; ValueError do hàm nghiệp vụ ném được main() in thành "Lỗi: ..."
    if choice == "1":
        phone, points = find_member(members, input("Số điện thoại: "))
        print("Thành viên " + phone + ": " + str(points) + " điểm")
    elif choice == "2":
        phone = register(members, input("Số điện thoại: "))
        print("Đã đăng ký " + phone + ", điểm: 0")
    elif choice == "3":
        phone, _ = find_member(members, input("Số điện thoại: "))     # kiểm tra số trước khi hỏi tiền
        amount = input("Số tiền hóa đơn: ")
        earned, total = add_points(members, phone, amount)
        print("Đã tích " + str(earned) + " điểm cho " + phone + ". Tổng điểm: " + str(total))
    elif choice == "4":
        phone, _ = find_member(members, input("Số điện thoại: "))
        used = input("Số điểm đổi: ")
        used, left = redeem_points(members, phone, used)
        print("Đã đổi " + str(used) + " điểm cho " + phone + ". Còn lại: " + str(left))
    elif choice == "5":
        phone = cancel_card(members, input("Số điện thoại: "))
        print("Đã hủy thẻ " + phone)
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    members = make_members()
    while True:
        print(MENU)
        try:
            choice = input("Chọn chức năng (1-6): ").strip()
            if choice == "6":
                print("Tạm biệt! Số thành viên: " + str(len(members)))
                break
            handle(members, choice)
        except ValueError as error:
            print("Lỗi: " + str(error))
        except EOFError:        # hết dữ liệu nhập: thoát an toàn
            break
        print()


if __name__ == "__main__":
    main()
