POINT_UNIT = 1000       # mỗi 1.000 đồng được 1 điểm
MIN_AMOUNT = 1000

MSG_PHONE = "Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0"
MSG_EXISTS = "Số điện thoại đã là thành viên"
MSG_AMOUNT = "Số tiền phải là số nguyên từ 1000 trở lên"
MSG_REDEEM = "Số điểm đổi phải là số nguyên dương"


def normalize_phone(text):
    # Có sẵn (dựng lại): bỏ khoảng trắng và dấu chấm
    return text.replace(" ", "").replace(".", "")


def make_members():
    # Dữ liệu mẫu: khóa là số điện thoại đã chuẩn hóa, giá trị là số điểm
    return {
        "0912345678": 120,
        "0987654321": 45,
        "0903111222": 0,
        "0933444555": 310,
    }


def check_phone(text):
    # Chuẩn hóa rồi kiểm tra: đúng 10 chữ số, bắt đầu bằng 0. Trả số đã chuẩn hóa.
    phone = normalize_phone(text.strip())
    if len(phone) != 10 or not (phone.isascii() and phone.isdigit()) or phone[0] != "0":
        raise ValueError(MSG_PHONE)
    return phone


def find_member(members, phone_text):
    # Trả (số đã chuẩn hóa, điểm). Sai dạng hoặc không có thành viên thì báo ValueError.
    phone = check_phone(phone_text)
    if phone not in members:                # tra dict: O(1)
        raise ValueError("Không có thành viên " + phone)
    return phone, members[phone]


def register(members, phone_text):
    # Đăng ký với 0 điểm; trả số đã chuẩn hóa
    phone = check_phone(phone_text)
    if phone in members:
        raise ValueError(MSG_EXISTS)
    members[phone] = 0
    return phone


def parse_positive_int(text, message):
    # Chỉ nhận chuỗi toàn chữ số ASCII (loại âm, thập phân, chữ, rỗng, "1_0")
    text = text.strip()
    if not (text.isascii() and text.isdigit()):
        raise ValueError(message)
    return int(text)


def add_points(members, phone_text, amount_text):
    # Tích điểm theo hóa đơn; trả (điểm vừa tích, tổng điểm). Lỗi thì điểm không đổi.
    phone, points = find_member(members, phone_text)
    amount = parse_positive_int(amount_text, MSG_AMOUNT)
    if amount < MIN_AMOUNT:
        raise ValueError(MSG_AMOUNT)
    earned = amount // POINT_UNIT
    members[phone] = points + earned
    return earned, members[phone]


def redeem_points(members, phone_text, points_text):
    # Đổi điểm; trả (điểm đã đổi, điểm còn lại). Lỗi thì điểm không đổi.
    phone, points = find_member(members, phone_text)
    used = parse_positive_int(points_text, MSG_REDEEM)
    if used <= 0:
        raise ValueError(MSG_REDEEM)
    if used > points:
        raise ValueError("Không đủ điểm (hiện có " + str(points) + ")")
    members[phone] = points - used
    return used, members[phone]


def cancel_card(members, phone_text):
    # Hủy thẻ; trả số đã chuẩn hóa
    phone, _ = find_member(members, phone_text)
    del members[phone]
    return phone
