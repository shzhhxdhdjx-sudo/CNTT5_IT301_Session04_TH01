"""Nghiệp vụ thẻ thành viên Highlands Coffee: lịch sử hóa đơn của một hội viên.

Lịch sử là list số tiền các hóa đơn (đồng), cũ trước mới sau. Các hàm tính toán viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

SAMPLE_BILLS = [45000, 120000, 59000, 35000, 210000, 65000]


def make_bills():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return SAMPLE_BILLS[:]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def total_points(bills):
    """Tổng điểm: mỗi hóa đơn được (số tiền // 10000) điểm. Đệ quy, không vòng lặp.
    
    Trường hợp cơ sở: list rỗng -> 0 điểm.
    Bước đệ quy: điểm của phần tử đầu + total_points(phần còn lại).
    """
    if not bills:  # Trường hợp cơ sở: list rỗng
        return 0
    # Tách phần tử đầu và phần còn lại
    first = bills[0]
    rest = bills[1:]
    return (first // 10000) + total_points(rest)


def count_big(bills, threshold):
    """Số hóa đơn có số tiền >= threshold. Đệ quy, không vòng lặp.
    
    Trường hợp cơ sở: list rỗng -> 0 hóa đơn.
    Bước đệ quy: (1 nếu phần tử đầu >= threshold else 0) + count_big(phần còn lại, threshold).
    """
    if not bills:  # Trường hợp cơ sở: list rỗng
        return 0
    first = bills[0]
    rest = bills[1:]
    count = 1 if first >= threshold else 0
    return count + count_big(rest, threshold)


def largest(bills):
    """Hóa đơn lớn nhất; lịch sử rỗng trả None. Đệ quy, không vòng lặp, không dùng max().
    
    Trường hợp cơ sở: list rỗng -> None; list 1 phần tử -> phần tử đó.
    Bước đệ quy: so sánh phần tử đầu với largest(phần còn lại), trả về cái lớn hơn.
    """
    if not bills:  # Trường hợp cơ sở: list rỗng
        return None
    if len(bills) == 1:  # Trường hợp cơ sở: chỉ 1 phần tử
        return bills[0]
    first = bills[0]
    rest = bills[1:]
    max_rest = largest(rest)
    return first if first > max_rest else max_rest


def add_bill(bills, amount_text):
    """Thêm hóa đơn vào cuối lịch sử, trả về số tiền. Lỗi (lịch sử giữ nguyên):
    "Số tiền phải là số nguyên từ 1.000 đến 5.000.000"."""
    # Loại bỏ khoảng trắng
    amount_text = amount_text.strip()
    
    # Kiểm tra có phải số nguyên không
    try:
        amount = int(amount_text)
    except ValueError:
        raise ValueError("Số tiền phải là số nguyên từ 1.000 đến 5.000.000")
    
    # Kiểm tra khoảng hợp lệ
    if amount < 1000 or amount > 5000000:
        raise ValueError("Số tiền phải là số nguyên từ 1.000 đến 5.000.000")
    
    # Thêm vào cuối list
    bills.append(amount)
    return amount


def tier(points):
    """Có sẵn. Hạng thẻ theo điểm: dưới 50 "Thành viên", từ 50 "Bạc", từ 100 "Vàng", từ 200 "Kim cương"."""
    if points >= 200:
        return "Kim cương"
    if points >= 100:
        return "Vàng"
    if points >= 50:
        return "Bạc"
    return "Thành viên"
