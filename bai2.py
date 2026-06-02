shop_name = ""
product_name = ""
product_description = ""
category = ""
keyword_list = []
discount_code_list = []

while True:
    print("\n===== MENU =====")
    print("1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên Shop")
    print("3. Kiểm tra mã giảm giá hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ!")
        continue

    choice = int(choice)

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ!")
        continue

    if choice == 1:

        shop_name = input("Nhập tên shop: ")
        product_name = input("Nhập tên sản phẩm: ")
        product_description = input("Nhập mô tả sản phẩm: ")
        category = input("Nhập danh mục sản phẩm: ")
        keywords = input(
            "Nhập danh sách từ khóa tìm kiếm (cách nhau bởi dấu phẩy): "
        )

        if shop_name.strip() == "":
            print("Tên shop không được bỏ trống")
            continue

        if product_description.strip() == "":
            print("Mô tả sản phẩm không được rỗng")
            continue

        shop_name = shop_name.strip()
        product_name = product_name.strip().title()
        product_description = product_description.strip()
        category = category.strip().lower()

        keyword_list = []

        for keyword in keywords.split(","):
            keyword = keyword.strip()
            if keyword != "":
                keyword_list.append(keyword)

        print("\n===== BÁO CÁO THỐNG KÊ =====")
        print("Tên shop:", shop_name)
        print("Tên sản phẩm:", product_name)
        print("Mô tả sản phẩm:", product_description)

        print("Độ dài mô tả sản phẩm:",
              len(product_description))

        print("Danh mục sản phẩm:",
              category)

        print("Danh sách từ khóa:",
              ", ".join(keyword_list))

        print("Số lượng từ khóa:",
              len(keyword_list))

        print("Mô tả chữ thường:")
        print(product_description.lower())

        print("Mô tả chữ hoa:")
        print(product_description.upper())

    elif choice == 2:

        if shop_name == "":
            print("Chưa có dữ liệu shop.")
            continue

        normalized_shop = shop_name.strip().lower()

        while "  " in normalized_shop:
            normalized_shop = normalized_shop.replace("  ", " ")

        normalized_shop = normalized_shop.replace(" ", "-")

        if not normalized_shop.startswith("shop-"):
            normalized_shop = "shop-" + normalized_shop

        print("\n===== CHUẨN HÓA TÊN SHOP =====")
        print("Tên shop ban đầu:", shop_name)
        print("Tên shop chuẩn hóa:", normalized_shop)

    elif choice == 3:

        discount_code = input(
            "Nhập mã giảm giá cần kiểm tra: "
        ).strip()

        if discount_code == "":
            print("Mã giảm giá không được rỗng")

        elif " " in discount_code:
            print("Mã giảm giá không được chứa khoảng trắng")

        elif len(discount_code) < 6 or len(discount_code) > 12:
            print("Mã giảm giá phải có độ dài từ 6 đến 12 ký tự")

        elif discount_code != discount_code.upper():
            print("Mã giảm giá phải được viết hoa toàn bộ")

        elif not discount_code.isalnum():
            print("Mã giảm giá chỉ được chứa chữ cái và chữ số")

        elif not discount_code.startswith("SALE"):
            print("Mã giảm giá phải bắt đầu bằng SALE")

        else:
            print("Mã giảm giá hợp lệ")

            discount_code_list.append(discount_code)

            print("Danh sách mã giảm giá hiện tại:")
            print(", ".join(discount_code_list))

    elif choice == 4:

        if product_description == "":
            print("Chưa có mô tả sản phẩm.")
            continue

        keyword_find = input("Nhập từ khóa cần tìm: ")
        keyword_replace = input("Nhập từ khóa thay thế: ")

        count_keyword = product_description.count(
            keyword_find
        )

        if count_keyword > 0:

            new_description = product_description.replace(
                keyword_find,
                keyword_replace
            )

            print("\n===== KẾT QUẢ =====")
            print(
                "Số lần xuất hiện của từ khóa:",
                count_keyword
            )

            print("Mô tả sau khi thay thế:")
            print(new_description)

            product_description = new_description

        else:
            print(
                "Không tìm thấy từ khóa trong mô tả sản phẩm."
            )

    elif choice == 5:
        print("Thoát chương trình")
        break