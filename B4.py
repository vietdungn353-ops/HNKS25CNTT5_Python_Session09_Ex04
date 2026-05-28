list_order = order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:
    choice = input("""
            ----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----
            1. Thêm đơn hàng mới
            2. Sửa đơn hàng theo vị trí
            3. Xóa đơn hàng theo vị trí
            4. Quay lại menu chính 
                   
            Hãy nhập lựa chọn của bạn: """)
    if choice.isdigit():
        choice = int(choice)
        match choice:
            case 1:
                if len(order_list) == 0:
                    print("Danh sách đơn hàng đang trống")
                else:
                    print("Danh sách đơn hàng hiện tại: ")
                    for index, name in enumerate(order_list, start=1):
                        print(f"{index}. {name}")

            case 2:
                while True:
                    choice_v2 = input("""
                            ----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----
                            1. Thêm đơn hàng mới
                            2. Sửa đơn hàng theo vị trí
                            3. Xóa đơn hàng theo vị trí
                            4. Quay lại menu chính

                            Hãy nhập lựa chọn của bạn: """)
                    if choice_v2.isdigit():
                        choice_v2 = int(choice_v2)
                        match choice_v2:
                            case 1:
                                new_id_order = input("Hãy nhập mã đơn hàng: ")
                                new_status_order = input("Hãy nhập trạng thái đơn hàng: ")
                                new_id_order_check = new_id_order.strip().upper()
                                new_status_order_check = new_status_order.strip().upper()

                                id_order_completed = new_id_order_check + " - " + new_status_order_check
                                order_list.append(id_order_completed)
                                print(f"Danh sách đơn hàng: {order_list}")

                            case 2:
                                print(f"Danh sách đơn hàng: {order_list}")
                                index_input = input("Hãy nhập vị trí đơn hàng cần sửa: ")
                                if index_input.isdigit():
                                    index_input = int(index_input)
                                    if index_input >= len(order_list) or index_input < -len(order_list):
                                        print("Vị trí không hợp lệ")
                                    else:
                                        new_id_order = input("Hãy nhập mã đơn hàng: ")
                                        new_status_order = input("Hãy nhập trạng thái đơn hàng: ")
                                        new_id_order_check = new_id_order.strip().upper()
                                        new_status_order_check = new_status_order.strip().upper()

                                        id_order_completed = new_id_order_check + " - " + new_status_order_check
                                        order_list[index_input - 1] = id_order_completed
                                        print(f"Danh sách đơn hàng: {order_list}")
                                else:
                                    print("Hãy nhập số nguyên")
                                    
                            case 3:
                                index_input = input("Hãy nhập vị trí đơn hàng cần xóa: ")
                                if index_input.isdigit():
                                    index_input = int(index_input)
                                    if index_input >= len(order_list) or index_input < -len(order_list):
                                        print("Không tồn tại đơn hàng ở vị trí này")
                                    else:
                                        delete_order = order_list.pop(index_input - 1)
                                        print(f"Danh sách đơn hàng: {order_list}")
                                else:
                                    print("Hãy nhập số nguyên")
                            case 4:
                                print("Quay lại MENU chính thành công")
                                break
                            case _:
                                print("Hãy nhập lựa chọn từ (1-4)")
                    else:
                        print("Hãy nhập số nguyên")
                
            case 3:
                pending_list = 0
                delivering_list = 0
                cancelled_list = 0
                completed_list = 0

                for index in range(len(order_list)):
                    status_order = order_list[index].split(" - ")[1]

                    if status_order == "PENDING":
                        pending_list += 1
                    elif status_order == "DELIVERING":
                        delivering_list += 1
                    elif status_order == "COMPLETED":
                        completed_list += 1
                    elif status_order == "CANCELLED":
                        cancelled_list += 1
                
                total = pending_list + delivering_list + completed_list + cancelled_list

                print(f"""
                ===== THỐNG KÊ ĐƠN HÀNG =====
                PENDING: {pending_list}
                DELIVERING: {delivering_list}
                COMPLETED: {completed_list}
                CANCELLED: {cancelled_list}
                Tổng số đơn hàng: {total}
                """)

            case 4:
                print("Thoát chương trình")
                break
            case _:
                print("Hãy nhập số từ (1-4)")
    else:
        print("Hãy nhập số nguyên")