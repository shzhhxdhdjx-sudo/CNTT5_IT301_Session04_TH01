# Phân tích và thiết kế: thẻ thành viên Highlands

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lịch sử và điểm | Không có input từ người dùng (chỉ dùng list bills) | - Danh sách hóa đơn: `1. 45.000đ`<br>`2. 120.000đ`<br>...<br>- Tổng kết: `Điểm: 51 - Hạng: Bạc` | - Lịch sử rỗng: `Chưa có hóa đơn nào.` |
| 2. Thêm hóa đơn | Số tiền hóa đơn (chuỗi nhập từ bàn phím) | `Đã thêm hóa đơn 95.000đ. Điểm mới: 60.` | - Sai định dạng/số: `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000`<br>- Lịch sử không thay đổi khi lỗi |
| 3. Đếm hóa đơn lớn | Ngưỡng (chuỗi nhập từ bàn phím, số nguyên dương) | `Có 4 hóa đơn từ 60.000đ trở lên.` | - Sai định dạng/không dương: `Lỗi: Ngưỡng phải là số nguyên dương`<br>- Lịch sử rỗng: in `Có 0 hóa đơn từ ...` |
| 4. Hóa đơn lớn nhất | Không có input từ người dùng | `Hóa đơn lớn nhất: 210.000đ` | - Lịch sử rỗng: `Chưa có hóa đơn nào.` |
| 5. Thoát | Không có input | `Cảm ơn quý khách. Hẹn gặp lại!` | - |
| Menu chọn | Số 1-5 (chuỗi) | Chuyển đến chức năng tương ứng | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

**Mã giả (Pseudocode):**

```
KHỞI TẠO: bills = make_bills()  // list lịch sử mẫu

LẶP VÔ TẬN:
    HIỂN THỊ menu
    ĐỌC choice từ bàn phím
    
    NẾU choice == "1":
        GỌI show_history(bills)
    NGƯỢC LẠI NẾU choice == "2":
        LẶP:
            ĐỌC amount_input
            THỬ:
                amount = add_bill(bills, amount_input)
                points = total_points(bills)
                IN "Đã thêm hóa đơn <money(amount)>. Điểm mới: <points>."
                THOÁT VÒNG LẶP
            BẮT ValueError e:
                IN "Lỗi: <e>"
    NGƯỢC LẠI NẾU choice == "3":
        GỌI count_menu(bills)
    NGƯỢC LẠI NẾU choice == "4":
        NẾU bills rỗng: IN "Chưa có hóa đơn nào."
        NGƯỢC LẠI: IN "Hóa đơn lớn nhất: <money(largest(bills))>"
    NGƯỢC LẠI NẾU choice == "5":
        IN "Cảm ơn quý khách. Hẹn gặp lại!"
        THOÁT CHƯƠNG TRÌNH
    NGƯỢC LẠI:
        IN "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| **total_points(bills)** | `bills == []` → trả về `0` | `(bills[0] // 10000) + total_points(bills[1:])` | Mỗi lần gọi đệ quy list ngắn đi 1 phần tử (`bills[1:]`), chắc chắn về `[]` sau n bước (n = len(bills)) |
| **count_big(bills, threshold)** | `bills == []` → trả về `0` | `(1 if bills[0] >= threshold else 0) + count_big(bills[1:], threshold)` | Tương tự, list `bills[1:]` ngắn dần, chắc chắn về `[]` |
| **largest(bills)** | 1. `bills == []` → `None`<br>2. `len(bills) == 1` → `bills[0]` | `first = bills[0]`<br>`max_rest = largest(bills[1:])`<br>`return first if first > max_rest else max_rest` | List `bills[1:]` ngắn dần, chắc chắn đạt trường hợp cơ sở (rỗng hoặc 1 phần tử) |

**Chuỗi lời gọi của `total_points([45000, 120000, 59000])`:**

```
total_points([45000, 120000, 59000])
= (45000 // 10000) + total_points([120000, 59000])
= 4 + total_points([120000, 59000])

total_points([120000, 59000])
= (120000 // 10000) + total_points([59000])
= 12 + total_points([59000])

total_points([59000])
= (59000 // 10000) + total_points([])
= 5 + total_points([])

total_points([]) = 0  // Trường hợp cơ sở

=> Quay ngược: 5 + 0 = 5
=> 12 + 5 = 17
=> 4 + 17 = 21
Kết quả: 21 điểm
```

## 4. Hội viên có 5.000 hóa đơn

**Độ sâu đệ quy:** Các hàm đệ quy này sẽ gọi chính mình 5.000 lần (mỗi lần tách 1 phần tử đầu).

**Vấn đề:** Python có giới hạn độ sâu đệ quy mặc định là **1000** (có thể xem bằng `sys.getrecursionlimit()`). Với 5.000 hóa đơn, sẽ phát sinh lỗi **`RecursionError: maximum recursion depth exceeded`**.

**Giải pháp thực tế:**
1. **Tăng giới hạn đệ quy**: `sys.setrecursionlimit(10000)` - nhưng không khuyến khích vì nguy cơ stack overflow.
2. **Dùng vòng lặp (iteration)** thay vì đệ quy - đây là cách đúng cho dữ liệu lớn.
3. **Đệ quy đuôi (tail recursion)** - Python không tối ưu hóa đệ quy đuôi.
4. **Chia nhỏ bài toán** - không áp dụng được cho bài này.

**Kết luận:** Các hàm đệ quy này chỉ phù hợp với dữ liệu nhỏ (dưới ~900 phần tử). Với 5.000 hóa đơn, bắt buộc phải viết lại bằng vòng lặp `for`/`while` để tránh tràn ngăn xếp.
