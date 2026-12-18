# PHÂN TÍCH & THIẾT KẾ – WinMart Member Points CLI

Thành viên lưu bằng `dict`: **khóa = số điện thoại đã chuẩn hóa** (10 chữ số, bắt đầu bằng 0), **giá trị = số điểm**. Chuẩn hóa: bỏ khoảng trắng hai đầu, khoảng trắng và dấu chấm trong số.

## 1. Input / Output từng chức năng

| Chức năng | Input | Output trường hợp thường | Trường hợp biên (bẫy) |
|---|---|---|---|
| 1. Tra điểm | số điện thoại | `Thành viên <số>: <điểm> điểm` | `0912 345 678`, `0912.345.678`, `0912345678` cùng một thành viên (bẫy 1). Sai dạng (9/11 chữ số, không bắt đầu bằng 0, có chữ, rỗng) → `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0` (bẫy 2). Không có / đã hủy → `Lỗi: Không có thành viên <số>` (bẫy 4) |
| 2. Đăng ký | số điện thoại | `Đã đăng ký <số>, điểm: 0` | Đã có (viết kiểu nào cũng vậy) → `Lỗi: Số điện thoại đã là thành viên`; sai dạng như trên |
| 3. Tích điểm | số điện thoại, số tiền | `Đã tích <p> điểm cho <số>. Tổng điểm: <t>`; p = tiền // 1000 | Kiểm tra số điện thoại trước khi hỏi số tiền. Tiền < 1000, âm, thập phân, chữ, rỗng → `Lỗi: Số tiền phải là số nguyên từ 1000 trở lên`; điểm không đổi (bẫy 3). Thẻ đã hủy → không có thành viên (bẫy 4) |
| 4. Đổi điểm | số điện thoại, số điểm | `Đã đổi <p> điểm cho <số>. Còn lại: <t>` | 0, âm, thập phân, chữ → `Lỗi: Số điểm đổi phải là số nguyên dương`; nhiều hơn đang có → `Lỗi: Không đủ điểm (hiện có <điểm>)`; điểm không đổi (bẫy 3) |
| 5. Hủy thẻ | số điện thoại | `Đã hủy thẻ <số>` | Sau khi hủy, mọi thao tác trên số đó báo `Không có thành viên <số>` (bẫy 4); có thể đăng ký lại |
| 6. Thoát | không | `Tạm biệt! Số thành viên: <n>` | — |
| Menu sai | chuỗi bất kỳ | `Lựa chọn không hợp lệ.` rồi in lại menu | không dừng chương trình |

> Các thông báo thành công của chức năng 3, 4, 5, 6 và `Lựa chọn không hợp lệ.` là bản mình đặt (đề không ghi); nếu đề/`kiem_tra.py` quy định câu chữ khác thì sửa trong `main.py` cho khớp.

## 2. Luồng chương trình (mã giả)

```
members = make_members()          # dict {số: điểm}
lặp:
    in menu; đọc lựa chọn (hết dữ liệu nhập → thoát)
    "6": in số thành viên, thoát
    "1": phone, điểm = find_member(nhập số)          # chuẩn hóa + kiểm tra dạng + kiểm tra tồn tại
    "2": phone = register(nhập số)                    # chuẩn hóa + kiểm tra dạng + chưa có
    "3": find_member(số) rồi mới nhập tiền; kiểm tra tiền (số nguyên >= 1000); điểm += tiền // 1000
    "4": find_member(số) rồi mới nhập điểm; kiểm tra (số nguyên dương, <= điểm hiện có); điểm -= số đổi
    "5": find_member(số); xóa khỏi dict
    khác: "Lựa chọn không hợp lệ."
    mọi ValueError → in "Lỗi: <thông báo>", không đổi dữ liệu, không dừng chương trình
```

## 3. Vì sao dict nhanh hơn list khi tra theo số điện thoại?

- **list:** tìm tuần tự, so sánh từng thành viên → **O(n)** mỗi lần tra. Với n = 200.000: trung bình ≈ 100.000 phép so sánh nếu có trong danh sách, 200.000 nếu không có. 100.000 lần tra ≈ **10 tỉ đến 20 tỉ** phép so sánh (10¹⁰ – 2·10¹⁰), cỡ hàng chục giây đến vài phút.
- **dict (bảng băm):** băm số điện thoại ra vị trí rồi so sánh với vài khóa trong ô đó → **O(1) trung bình** mỗi lần tra, mỗi lần ~1 phép băm và vài phép so sánh. 100.000 lần tra ≈ **vài trăm nghìn** phép so sánh trong tổng cộng. Đo thực tế: 100.000 lần tra trên 200.000 thành viên mất khoảng 0,05 giây (kể cả chuẩn hóa), thấp hơn nhiều so với mức 2 giây của đề.

Vì vậy hàm nghiệp vụ không bao giờ duyệt toàn bộ `members` để tìm một số điện thoại.

## 4. Vì sao phải chuẩn hóa số điện thoại trước khi tra dict?

Dict so khớp khóa **đúng từng ký tự**: `"0912 345 678"`, `"0912.345.678"`, `"0912345678"` là ba chuỗi khác nhau với ba giá trị băm khác nhau. Nếu bỏ bước chuẩn hóa:
- **Tra** theo `"0912 345 678"` sẽ báo "không có thành viên" dù khách đã có thẻ (tra trượt).
- **Đăng ký** lại bằng kiểu viết khác sẽ **tạo thêm một thẻ thứ hai** cho cùng một số (lỗi của bản thử nghiệm dùng list), điểm bị tách làm hai thẻ.
- **Tích điểm, đổi điểm** có thể đi vào thẻ sai hoặc báo lỗi sai.

Chuẩn hóa một lần ở cửa vào (`check_phone`) rồi mọi thao tác chỉ làm việc với khóa chuẩn, đảm bảo mỗi khách đúng một khóa.
