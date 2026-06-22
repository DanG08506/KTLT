"""Module 6: Hàm main và khởi chạy chương trình.

Điểm vào của chương trình: khởi tạo kho dữ liệu, dịch vụ nghiệp vụ và
vòng lặp menu chính.
"""

import os

from module2_luutru import TextRepository
from module3_nghiepvu import DormService
from module5_menu import (
    show_main_menu,
    room_menu,
    student_menu,
    contract_menu,
    billing_menu,
    report_menu,
)


def main():
    data_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
    service = DormService(TextRepository(data_dir))

    while True:
        show_main_menu()
        choice = input("Chọn menu: ").strip()

        if choice == "1":
            room_menu(service)
        elif choice == "2":
            student_menu(service)
        elif choice == "3":
            contract_menu(service)
        elif choice == "4":
            billing_menu(service)
        elif choice == "5":
            report_menu(service)
        elif choice == "0":
            service.save_all()
            print("Đã lưu dữ liệu vào file text. Kết thúc chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng thử lại.")


if __name__ == "__main__":
    main()
