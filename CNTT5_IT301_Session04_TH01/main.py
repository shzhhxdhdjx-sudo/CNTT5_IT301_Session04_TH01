"""Chương trình menu dòng lệnh thẻ thành viên Highlands Coffee. Chạy: python main.py"""
from tich_diem import make_bills, money, total_points, count_big, largest, add_bill, tier


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def show_history(bills):
    """Chức năng 1: mỗi hóa đơn một dòng có số thứ tự, rồi "Điểm: <p> - Hạng: <hạng>"; rỗng in "Chưa có hóa đơn nào."."""
    if not bills:
        print("Chưa có hóa đơn nào.")
        return
    
    # In từng hóa đơn với số thứ tự
    for i, bill in enumerate(bills, 1):
        print(f"{i}. {money(bill)}")
    
    # Tính tổng điểm và hạng
    points = total_points(bills)
    rank = tier(points)
    print(f"Điểm: {points} - Hạng: {rank}")


def count_menu(bills):
    """Chức năng 3: hỏi ngưỡng (số nguyên dương), in "Có <k> hóa đơn từ <ngưỡng> trở lên."."""
    threshold_input = input("Ngưỡng (đồng): ").strip()
    try:
        threshold = int(threshold_input)
        if threshold <= 0:
            raise ValueError
    except ValueError:
        print("Lỗi: Ngưỡng phải là số nguyên dương")
        return
    
    count = count_big(bills, threshold)
    print(f"Có {count} hóa đơn từ {money(threshold)} trở lên.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    bills = make_bills()
    
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            show_history(bills)
        elif choice == "2":
            # Chức năng 2: Thêm hóa đơn
            amount_input = input("Số tiền hóa đơn (đồng): ").strip()
            try:
                amount = add_bill(bills, amount_input)
                points = total_points(bills)
                print(f"Đã thêm hóa đơn {money(amount)}. Điểm mới: {points}.")
            except ValueError as e:
                print(f"Lỗi: {e}")
        elif choice == "3":
            count_menu(bills)
        elif choice == "4":
            # Chức năng 4: Hóa đơn lớn nhất
            if not bills:
                print("Chưa có hóa đơn nào.")
            else:
                max_bill = largest(bills)
                print(f"Hóa đơn lớn nhất: {money(max_bill)}")
        elif choice == "5":
            # Chức năng 5: Thoát
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
