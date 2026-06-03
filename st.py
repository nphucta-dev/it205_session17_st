"""
PHÂN TÍCH INPUT / OUTPUT

1. Input

- Lựa chọn menu (int)
- Mã sản phẩm (str)
- Số lượng mua (int)
- Số lượng đổi/trả (int)
- Phần trăm giảm giá (int)
- Số lượng nhập kho (int)

----------------------------------------------------------

2. Output

- Danh sách sản phẩm hiện tại
- Trạng thái tồn kho
- Tổng tiền khách thanh toán
- Số tiền hoàn trả cho khách
- Thông báo áp dụng giảm giá thành công
- Thông báo nhập kho thành công
- Thông báo lỗi dữ liệu không hợp lệ
- Thông báo không tìm thấy sản phẩm
- Thông báo thoát chương trình

ĐỀ XUẤT GIẢI PHÁP

- Sử dụng List để lưu danh sách sản phẩm.
- Mỗi sản phẩm được lưu bằng Dictionary.
- Sử dụng while True để hiển thị menu liên tục.
- Sử dụng match-case để xử lý các chức năng.
- Sử dụng strip() và upper() để chuẩn hóa mã sản phẩm.
- Kiểm tra sản phẩm tồn tại trước khi xử lý.
- Kiểm tra số lượng nhập vào phải là số nguyên dương.
- Kiểm tra phần trăm giảm giá trong khoảng từ 0 đến 70.
- Khi bán hàng:
    + Giảm quantity
    + Tăng sold
    + Tính tiền sau giảm giá
- Khi đổi trả:
    + Giảm sold
    + Tăng quantity
    + Tăng returned
    + Tính tiền hoàn trả
- Khi áp dụng giảm giá:
    + Cập nhật discount
- Khi nhập kho:
    + Tăng quantity

THIẾT KẾ THUẬT TOÁN (PSEUDOCODE)

Khởi tạo product_list

while True:

    Hiển thị menu

    Nhập lựa chọn

    Nếu dữ liệu không phải số:
        Báo lỗi
        continue

    match menu_choice:

        case 1:
            Hiển thị danh sách sản phẩm
            Xác định trạng thái tồn kho

        case 2:
            Nhập mã sản phẩm
            Nhập số lượng mua

            Kiểm tra hợp lệ

            Nếu đủ hàng:
                Tính giá sau giảm
                Tính tổng tiền
                Cập nhật sold
                Cập nhật quantity

        case 3:
            Nhập mã sản phẩm
            Nhập số lượng đổi trả

            Kiểm tra hợp lệ

            Nếu hợp lệ:
                Giảm sold
                Tăng quantity
                Tăng returned
                Tính tiền hoàn trả

        case 4:
            Nhập mã sản phẩm
            Nhập phần trăm giảm giá

            Kiểm tra từ 0 đến 70

            Cập nhật discount

        case 5:
            Nhập mã sản phẩm
            Nhập số lượng nhập

            Kiểm tra hợp lệ

            Cộng thêm vào quantity

        case 6:
            Thoát chương trình

        case _:
            Báo lỗi
"""     


# KHAI BÁO DỮ LIỆU BAN ĐẦU


product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
        "returned": 1,
        "discount": 0
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3,
        "returned": 0,
        "discount": 10
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
        "returned": 1,
        "discount": 15
    }
]


# CHƯƠNG TRÌNH CHÍNH


while True:

    print("\n===== HỆ THỐNG QUẢN LÝ GIAO DỊCH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Xử lý đổi trả sản phẩm")
    print("4. Áp dụng giảm giá cho sản phẩm")
    print("5. Nhập thêm hàng vào kho cửa hàng")
    print("6. Thoát chương trình")

    menu_choice = input("Nhập lựa chọn: ").strip()

    if not menu_choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    menu_choice = int(menu_choice)

    match menu_choice:

        
        # HIỂN THỊ DANH SÁCH SẢN PHẨM
        
        case 1:

            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống.")
            else:

                print("\nDanh sách sản phẩm hiện tại:\n")

                for index, product in enumerate(product_list, start=1):

                    if product["quantity"] == 0:
                        stock_status = "Hết hàng"
                    elif product["quantity"] <= 5:
                        stock_status = "Sắp hết hàng"
                    else:
                        stock_status = "Còn hàng"

                    print(
                        f"{index}. "
                        f"Mã SP: {product['product_id']} | "
                        f"Tên: {product['product_name']} | "
                        f"Giá: {product['price']} | "
                        f"Tồn kho: {product['quantity']} | "
                        f"Đã bán: {product['sold']} | "
                        f"Đổi trả: {product['returned']} | "
                        f"Giảm giá: {product['discount']}% | "
                        f"Trạng thái: {stock_status}"
                    )

        
        # BÁN SẢN PHẨM
        
        case 2:

            product_id = input(
                "Nhập mã sản phẩm khách muốn mua: "
            ).strip().upper()

            quantity_buy = input(
                "Nhập số lượng khách mua: "
            ).strip()

            if not quantity_buy.isdigit() or int(quantity_buy) <= 0:
                print("Số lượng mua không hợp lệ")
                continue

            quantity_buy = int(quantity_buy)

            found = False

            for product in product_list:

                if product["product_id"] == product_id:

                    found = True

                    if quantity_buy > product["quantity"]:
                        print("Số lượng trong kho không đủ để bán")
                        break

                    discount_price = (
                        product["price"]
                        * (100 - product["discount"])
                        / 100
                    )

                    total_payment = discount_price * quantity_buy

                    product["quantity"] -= quantity_buy
                    product["sold"] += quantity_buy

                    print("Bán hàng thành công!")
                    print("Tổng tiền khách cần thanh toán:",
                          int(total_payment))

                    break

            if not found:
                print("Không tìm thấy sản phẩm cần bán")

        
        # XỬ LÝ ĐỔI TRẢ
        
        case 3:

            product_id = input(
                "Nhập mã sản phẩm khách muốn đổi/trả: "
            ).strip().upper()

            return_quantity = input(
                "Nhập số lượng đổi/trả: "
            ).strip()

            if not return_quantity.isdigit() or int(return_quantity) <= 0:
                print("Số lượng đổi/trả không hợp lệ")
                continue

            return_quantity = int(return_quantity)

            found = False

            for product in product_list:

                if product["product_id"] == product_id:

                    found = True

                    if return_quantity > product["sold"]:
                        print(
                            "Số lượng đổi/trả không được vượt quá số lượng đã bán"
                        )
                        break

                    product["sold"] -= return_quantity
                    product["quantity"] += return_quantity
                    product["returned"] += return_quantity

                    refund_price = (
                        product["price"]
                        * (100 - product["discount"])
                        / 100
                    )

                    refund_money = refund_price * return_quantity

                    print("Xử lý đổi/trả thành công!")
                    print("Số tiền hoàn lại:",
                          int(refund_money))

                    break

            if not found:
                print("Không tìm thấy sản phẩm cần đổi trả")

        
        # ÁP DỤNG GIẢM GIÁ
        
        case 4:

            product_id = input(
                "Nhập mã sản phẩm cần áp dụng giảm giá: "
            ).strip().upper()

            discount_percent = input(
                "Nhập phần trăm giảm giá: "
            ).strip()

            if not discount_percent.isdigit():
                print("Phần trăm giảm giá không hợp lệ")
                continue

            discount_percent = int(discount_percent)

            if discount_percent < 0 or discount_percent > 70:
                print("Phần trăm giảm giá không hợp lệ")
                continue

            found = False

            for product in product_list:

                if product["product_id"] == product_id:

                    found = True

                    product["discount"] = discount_percent

                    print("Áp dụng giảm giá thành công!")
                    break

            if not found:
                print("Không tìm thấy sản phẩm cần áp dụng giảm giá")

        
        # NHẬP THÊM HÀNG
        
        case 5:

            product_id = input(
                "Nhập mã sản phẩm cần nhập thêm: "
            ).strip().upper()

            import_quantity = input(
                "Nhập số lượng nhập thêm: "
            ).strip()

            if not import_quantity.isdigit() or int(import_quantity) <= 0:
                print("Số lượng nhập kho không hợp lệ")
                continue

            import_quantity = int(import_quantity)

            found = False

            for product in product_list:

                if product["product_id"] == product_id:

                    found = True

                    product["quantity"] += import_quantity

                    print("Nhập kho thành công!")
                    break

            if not found:
                print("Không tìm thấy sản phẩm cần nhập kho")

        
        # THOÁT CHƯƠNG TRÌNH
        
        case 6:

            print("Thoát chương trình")
            break

        
        # MENU KHÔNG HỢP LỆ
        
        case _:

            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")