order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:
    print("===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")

    choice = input("hãy nhập vào lựa chọn:")

    if not choice in ["1", "2", "3", "4", "5"]:
        print("lựa chọn không hợp lệ!")
        continue

    if choice == "1":
        if len(order_list) == 0:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("Danh sách đơn hàng hiện tại:")

        for i in range(len(order_list)):
            print(f"{i + 1}. {order_list[i]}")

    elif choice == "2":
        while True:
            print("=== menu thêm sửa xóa ===")
            print("1.thêm đơn mới")
            print("2.sửa đơn hàng")
            print("3.xóa đơn hàng")
            print("4.thoát chương trình")

            choose = input("hãy nhập lựa chọn:")

            if not choose in ["1", "2", "3"]:
                print("lựa chọn không hợp lệ!")
                continue

            if choose == "1":
                new_code_orders = input("hãy nhập vào mã:").strip().upper()
                new_status_order = input("hãy nhập trạng thái đơn hàng:").strip().upper()


                new_order = new_code_orders + " - " + new_status_order

                order_list.append(new_order)

            elif choose == "2":
                order_idx = input("hãy nhập vị trí cần xóa:").strip()

                order_idx = order_idx - 1

                if 1 <= order_idx <= len(order_list):
                    print("số bạn nhập không có tồn tại!")
                    break
                else:
                    new_code_orders = input("hãy nhập vào mã:").strip().upper()
                    new_status_order = input("hãy nhập trạng thái đơn hàng:").strip().upper()

                    new_order = new_code_orders + " - " + new_status_order
                    
                    order_list[order_idx] = new_order

            elif choose == "3":
                order_idx = input("hãy nhập vị trí cần xóa:").strip()

                order_idx = order_idx - 1
                
                if 1 <= order_idx <= len(order_list):
                    print("số bạn nhập không có tồn tại!")
                    break

                else:
                    deleted_order = order_list.pop(order_idx)
                    print("đã xóa thành công!")

            elif choose == "4":
                print("đã thoát")
                break

            else:
                print("lựa chọn không hợp lệ!")

    elif choice == "3":
        pending_count = 0
        delivering_count = 0
        completed_count = 0
        cancelled_count = 0
        
        for order in order_list:
            parts = order.split(" - ")
            status = parts[1]

            if status == "PENDING":
                pending_count += 1

            elif status == "DELIVERING":
                delivering_count += 1

            elif status == "COMPLETED":
                completed_count += 1

            elif status == "CANCELLED":
                cancelled_count += 1

        print("===== THỐNG KÊ ĐƠN HÀNG =====")
        print("PENDING:", pending_count)
        print("DELIVERING:", delivering_count)
        print("COMPLETED:", completed_count)
        print("CANCELLED:", cancelled_count)
        print("Tổng số đơn hàng:", len(order_list))

    elif choice == "4":
        print("đã thoát!")
        break

    else:
        print("lựa chọn không hợp lệ!")
        continue

