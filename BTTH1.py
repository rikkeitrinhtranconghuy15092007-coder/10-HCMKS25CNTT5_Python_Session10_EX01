# ================================================
#   HỆ THỐNG QUẢN LÝ GIỎ HÀNG SHOPEE - CLI
# ================================================

def print_header():
    print("\n" + "="*70)
    print(" " * 20 + "SHOPEE CART MANAGEMENT SYSTEM")
    print("="*70)


def show_cart(cart):
    if not cart:
        print("\nGiỏ hàng trống!")
        return
    
    print("\n" + "—" * 70)
    print(" " * 25 + "CHI TIẾT GIỎ HÀNG")
    print("—" * 70)
    print(f"{'STT':<3} | {'Mã SP':<6} | {'Tên Sản Phẩm':<30} | {'SL':<3} | {'Đơn Giá':<12} | {'Thành Tiền':<12}")
    print("-" * 70)
    
    total_qty = 0
    total_money = 0
    
    for i, item in enumerate(cart, 1):
        code, name, qty, price = item
        amount = qty * price
        print(f"{i:<3} | {code:<6} | {name:<30} | {qty:<3} | {price:>12,}đ | {amount:>12,}đ")
        total_qty += qty
        total_money += amount
    
    print("-" * 70)
    print(f"→ Tổng số lượng sản phẩm trong giỏ: {total_qty}")
    print(f"→ TỔNG TIỀN THANH TOÁN: {total_money:,}đ")
    print("—" * 70)


def find_product_index(cart, code):
    """Trả về index của sản phẩm theo mã, nếu không tìm thấy trả về -1"""
    for i, item in enumerate(cart):
        if item[0].upper() == code.upper():
            return i
    return -1


def add_product(cart):
    print("\n--- THÊM SẢN PHẨM MỚI / TĂNG SỐ LƯỢNG ---")
    try:
        code = input("Nhập Mã sản phẩm: ").strip()
        if not code:
            print("Lỗi: Mã sản phẩm không được để trống!")
            return
        
        name = input("Nhập Tên sản phẩm: ").strip()
        if not name:
            print("Lỗi: Tên sản phẩm không được để trống!")
            return
        
        qty = int(input("Nhập Số lượng: "))
        price = int(input("Nhập Đơn giá (đ): "))
        
        if qty <= 0 or price < 0:
            print("Lỗi: Số lượng phải > 0 và đơn giá phải >= 0!")
            return
        
        index = find_product_index(cart, code)
        
        if index != -1:
            # Tăng số lượng nếu đã tồn tại
            cart[index][2] += qty
            print(f"Đã tăng số lượng sản phẩm '{code}' thêm {qty}.")
        else:
            # Thêm mới
            cart.append([code.upper(), name, qty, price])
            print(f"Đã thêm sản phẩm mới '{name}' vào giỏ hàng.")
            
    except ValueError:
        print("Lỗi: Vui lòng nhập số hợp lệ cho số lượng và đơn giá!")


def update_quantity(cart):
    print("\n--- CẬP NHẬT SỐ LƯỢNG SẢN PHẨM ---")
    code = input("Nhập Mã sản phẩm cần cập nhật: ").strip()
    
    index = find_product_index(cart, code)
    if index == -1:
        print("Lỗi: Mã sản phẩm không tồn tại trong giỏ hàng.")
        return
    
    try:
        new_qty = int(input("Nhập số lượng mới: "))
        if new_qty <= 0:
            print("Lỗi: Số lượng phải lớn hơn 0!")
            return
        
        old_qty = cart[index][2]
        cart[index][2] = new_qty
        print(f"Đã cập nhật số lượng sản phẩm '{code}' từ {old_qty} → {new_qty}.")
        
    except ValueError:
        print("Lỗi: Vui lòng nhập số hợp lệ!")


def delete_product(cart):
    print("\n--- XÓA SẢN PHẨM KHỎI GIỎ HÀNG ---")
    code = input("Nhập Mã sản phẩm cần xóa: ").strip()
    
    index = find_product_index(cart, code)
    if index == -1:
        print("Lỗi: Mã sản phẩm không tồn tại trong giỏ hàng.")
        return
    
    name = cart[index][1]
    confirm = input(f"Bạn có chắc muốn xóa '{name}' (y/n)? ").strip().lower()
    
    if confirm == 'y':
        del cart[index]
        print(f"Đã xóa sản phẩm '{name}' khỏi giỏ hàng.")
    else:
        print("Đã hủy thao tác xóa.")


def main():
    # Dữ liệu mẫu ban đầu
    cart_items = [
        ["P001", "Dien thoai iPhone 15", 1, 25000000],
        ["P002", "Op lung Silicon", 2, 150000]
    ]
    
    while True:
        print_header()
        print("\n[1] Xem chi tiết giỏ hàng & Tính tổng tiền")
        print("[2] Thêm sản phẩm mới / Cộng dồn số lượng")
        print("[3] Cập nhật số lượng của một sản phẩm")
        print("[4] Xóa sản phẩm khỏi giỏ hàng")
        print("[5] Thoát chương trình")
        print("-" * 70)
        
        try:
            choice = int(input("\nMời bạn chọn chức năng (1-5): "))
            
            if choice == 1:
                show_cart(cart_items)
            elif choice == 2:
                add_product(cart_items)
            elif choice == 3:
                update_quantity(cart_items)
            elif choice == 4:
                delete_product(cart_items)
            elif choice == 5:
                print("\nCảm ơn bạn đã sử dụng hệ thống! Hẹn gặp lại.")
                break
            else:
                print("Lỗi: Vui lòng chọn số từ 1 đến 5.")
                
        except ValueError:
            print("Lỗi: Vui lòng nhập số!")
        
        input("\nNhấn Enter để tiếp tục...")


if __name__ == "__main__":
    main()