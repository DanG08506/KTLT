"""Module 5: Điều phối menu.

Hiển thị các menu, nhận lựa chọn của người dùng và gọi tới nghiệp vụ
(module 3) cùng các hàm hiển thị (module 4).
"""

from module4_hienthi import (
    print_rooms,
    print_students,
    print_contracts,
    print_invoices,
    print_service_pricing_policy,
    print_overdue_report,
    print_occupancy_report,
)


def show_main_menu():
    print("\n========== QUẢN LÝ KÝ TÚC XÁ ==========")
    print("1. Menu quản lý phòng")
    print("2. Menu quản lý sinh viên")
    print("3. Menu quản lý thuê phòng")
    print("4. Menu điện nước và hóa đơn")
    print("5. Menu báo cáo thống kê")
    print("0. Lưu và thoát")


def room_menu(service):
    while True:
        print("\n----- MENU QUẢN LÝ PHÒNG -----")
        print("1. Xem danh sách phòng")
        print("2. Quay lại")
        choice = input("Chọn chức năng: ").strip()

        if choice == "1":
            print_rooms(service)
        elif choice == "2":
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng thử lại.")


def student_menu(service):
    while True:
        print("\n----- MENU QUẢN LÝ SINH VIÊN -----")
        print("1. Thêm sinh viên")
        print("2. Xem danh sách sinh viên")
        print("0. Quay lại")
        choice = input("Chọn chức năng: ").strip()

        if choice == "1":
            student_id = input("MSSV: ").strip()
            full_name = input("Họ tên: ").strip()
            class_name = input("Lớp: ").strip()
            priority_type = input("Diện chính sách (Ưu tiên) [Có/Không]: ").strip()
            phone = input("Số điện thoại: ").strip()
            ok, msg = service.add_student(
                student_id, full_name, class_name, priority_type, phone
            )
            print(msg)
        elif choice == "2":
            print_students(service)
        elif choice == "0":
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng thử lại.")


def contract_menu(service):
    while True:
        print("\n----- MENU QUẢN LÝ THUÊ PHÒNG -----")
        print("1. Đăng ký phòng")
        print("2. Gia hạn hợp đồng")
        print("3. Chuyển phòng")
        print("4. Xem danh sách hợp đồng")
        print("0. Quay lại")
        choice = input("Chọn chức năng: ").strip()

        if choice == "1":
            student_id = input("MSSV: ").strip()
            room_id = input("Mã phòng: ").strip()
            start_date = input("Ngày bắt đầu (DD-MM-YYYY): ").strip()
            end_date = input("Ngày kết thúc (DD-MM-YYYY): ").strip()
            ok, msg = service.register_room(student_id, room_id, start_date, end_date)
            print(msg)
        elif choice == "2":
            contract_id = input("Mã hợp đồng: ").strip()
            new_end_date = input("Ngày kết thúc mới (DD-MM-YYYY): ").strip()
            ok, msg = service.renew_contract(contract_id, new_end_date)
            print(msg)
        elif choice == "3":
            student_id = input("MSSV: ").strip()
            new_room_id = input("Mã phòng mới: ").strip()
            ok, msg = service.transfer_room(student_id, new_room_id)
            print(msg)
        elif choice == "4":
            print_contracts(service)
        elif choice == "0":
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng thử lại.")


def billing_menu(service):
    while True:
        print("\n----- MENU ĐIỆN NƯỚC VÀ HÓA ĐƠN -----")
        print("1. Xem quy tắc tính phí điện nước")
        print("2. Ghi chỉ số điện nước")
        print("3. Tạo hóa đơn tháng")
        print("4. Đánh dấu đã thanh toán hóa đơn")
        print("5. Xem danh sách hóa đơn")
        print("0. Quay lại")
        choice = input("Chọn chức năng: ").strip()

        if choice == "1":
            print_service_pricing_policy()
        elif choice == "2":
            room_id = input("Mã phòng: ").strip()
            month = input("Tháng (VD 2026-05): ").strip()
            electric_start = input("Chỉ số điện đầu: ").strip()
            electric_end = input("Chỉ số điện cuối: ").strip()
            water_start = input("Chỉ số nước đầu: ").strip()
            water_end = input("Chỉ số nước cuối: ").strip()
            ok, msg = service.record_utility(
                room_id, month, electric_start, electric_end, water_start, water_end
            )
            print(msg)
        elif choice == "3":
            month = input("Tháng lập hóa đơn (VD 2026-05): ").strip()
            due_date = input("Hạn nộp (DD-MM-YYYY): ").strip()
            ok, msg = service.generate_monthly_invoices(month, due_date)
            print(msg)
        elif choice == "4":
            invoice_id = input("Mã hóa đơn: ").strip()
            ok, msg = service.pay_invoice(invoice_id)
            print(msg)
        elif choice == "5":
            print_invoices(service)
        elif choice == "0":
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng thử lại.")


def report_menu(service):
    while True:
        print("\n----- MENU BÁO CÁO THỐNG KÊ -----")
        print("1. Báo cáo danh sách sinh viên nợ phí quá hạn")
        print("2. Thống kê tỷ lệ lấp đầy theo loại phòng (4/6/8)")
        print("0. Quay lại")
        choice = input("Chọn chức năng: ").strip()

        if choice == "1":
            print_overdue_report(service)
        elif choice == "2":
            print_occupancy_report(service)
        elif choice == "0":
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng thử lại.")
