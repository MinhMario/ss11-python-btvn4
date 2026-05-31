product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]
while True:
    print("""===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====
1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho
2. Bán sản phẩm cho khách hàng
3. Nhập thêm hàng vào kho
4. Xem báo cáo doanh thu
5. Thoát chương trình""")

    choice = input("Nhập vào lựa chọn của bạn: ")
    while not choice.isdigit():
        print("Lựa chọn phải là số!")
        choice = input("Nhập vào lựa chọn của bạn: ")
    choice = int(choice)

    match choice:
        case 1:
            print("Danh sách sản phẩm hiện tại:")
            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                for i, p in enumerate(product_list, start=1):
                    if p["quantity"] == 0:
                        status = "Hết hàng"
                    elif p["quantity"] <= 5:
                        status = "Sắp hết hàng"
                    else:
                        status = "Còn hàng"
            print(f"{i}. Mã SP: {p['product_id']} | Tên: {p['product_name']} | Giá: {p['price']} | Tồn kho: {p['quantity']} | Đã bán: {p['sold']} | Trạng thái: {status}")  
        case 2:
            search_id=input('Nhập mã sản phẩm').strip().upper()
            exist=False
            for i in range (len(product_list)):
                if product_list[i]['product_id']==search_id:
                    exist=True
                    quantity_buy=input("Nhập số lượng mua")
                    if  not quantity_buy.isdigit() or int(quantity_buy)<=0:
                        print('Số lượng không hợp lệ')
                    else:
                        quantity_buy=int(quantity_buy)
                        if product_list[i]['quantity']<quantity_buy:
                            print('Số lượng không đủ')
                        else:
                            product_list[i]['quantity']-=quantity_buy
                            product_list[i]['sold']+=quantity_buy
                            total=quantity_buy*product_list[i]['price']
                            print('Số tiền khách cần thanh toán là:',total)
            if not exist:
                print("Sản phẩm không tồn tại")      
        case 3:
            add_id=input('nhập mã sản phẩm cần thêm')
            exist=False
            for i in range(len(product_list)):
                if product_list[i]['product_id']==add_id:
                    exist=True
                    add_quantity=input('Nhập số lượng sản phẩm cần thêm')
                    if int(add_quantity)<=0 or not add_quantity.isdigit():
                        print('Số lượng không hợp lệ')
                    else:
                        add_quantity=int(add_quantity)
                        product_list[i]['quantity']+=add_quantity
            if not exist:
                print("Sản phẩm không tồn tại")      
        case 4:
            print('BÁO CÁO DOANH THU CỬA HÀNG YODY')
            for i in range(len(product_list)):
                revenue=product_list[i]["sold"]*product_list[i]['price']
                total_revenue+=revenue
                print(f"{i+1}.{product_list[i]['product_name']}| Đã bán:{product_list[i]['sold']} | Doanh thu:{revenue}")
            print(f'Tổng doanh thu là {total_revenue}')
        case 5:
            print("Tạm biệt! Hẹn gặp lại.")
            break
        case _:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")