"""Module 4: Hiển thị thông tin.

Các hàm in danh sách và báo cáo ra màn hình.
"""

from module1_dinhnghia import (
    ELECTRIC_RATE_TIER_1,
    WATER_RATE_0_10,
    WATER_RATE_11_20,
    WATER_RATE_21_30,
    WATER_RATE_ABOVE_30,
    linear_search,
    days_between,
)


def print_rooms(service):
    print("\nDANH SÁCH PHÒNG")
    print("MãPhòng | LoạiPhòng | ĐơnGiá | SốNgười | SứcChứa | TìnhTrạng")
    for room in service.rooms:
        print(
            f"{room.room_id} | {room.room_type} | {room.unit_price} | "
            f"{room.occupied_count} | {room.max_capacity} | {room.status}"
        )


def print_students(service):
    print("\nDANH SÁCH SINH VIÊN")
    print("MSSV | HọTên | Lớp | Diện chính sách (Ưu tiên) | SĐT")
    for student in service.students:
        print(
            f"{student.student_id} | {student.full_name} | {student.class_name} | "
            f"{student.priority_type} | {student.phone}"
        )


def print_contracts(service):
    print("\nDANH SÁCH HỢP ĐỒNG")
    print("MãHĐ | MSSV | MãPhòng | NgàyBắtĐầu | NgàyKếtThúc | TrạngThái")
    for contract in service.contracts:
        status = "hoạt động" if contract.is_active() else "hết hiệu lực"
        print(
            f"{contract.contract_id} | {contract.student_id} | {contract.room_id} | "
            f"{contract.start_date} | {contract.end_date} | {status}"
        )


def print_invoices(service):
    print("\nDANH SÁCH HÓA ĐƠN THEO SINH VIÊN")
    print(f"{'MãHĐơn':<10} {'Tháng':<10} {'MSSV':<12} {'Họ và tên':<30} {'Phòng':<8} {'Tổng tiền':>14} {'Hạn nộp':<13} {'Trạng thái'}")
    print("-" * 110)
    for invoice in service.invoices:
        student = linear_search(service.students, lambda s, sid=invoice.student_id: s.student_id == sid)
        full_name = student.full_name if student is not None else "Không rõ"
        status = "✔ Đã đóng" if invoice.is_paid() else "✘ Chưa đóng"
        print(
            f"{invoice.invoice_id:<10} {invoice.month:<10} {invoice.student_id:<12} "
            f"{full_name:<30} {invoice.room_id:<8} {invoice.total_fee:>14,} {invoice.due_date:<13} {status}"
        )


def print_service_pricing_policy():
    print("\nBẢNG GIÁ DỊCH VỤ ĐANG ÁP DỤNG")
    print(f"- Điện: toàn bộ sản lượng tính theo bậc 1 = {ELECTRIC_RATE_TIER_1} đ/kWh")
    print("- Nước (lũy tiến):")
    print(f"  + 0-10 m3: {WATER_RATE_0_10} đ/m3")
    print(f"  + 11-20 m3: {WATER_RATE_11_20} đ/m3")
    print(f"  + 21-30 m3: {WATER_RATE_21_30} đ/m3")
    print(f"  + Trên 30 m3: {WATER_RATE_ABOVE_30} đ/m3")


def _calc_overdue_days(due_date, today):
    days = days_between(due_date, today)
    return days if days > 0 else 0


def print_overdue_report(service):
    today = input("Nhập ngày hiện tại (DD-MM-YYYY): ").strip()
    overdue = service.get_overdue_invoices(today)
    print("\nBÁO CÁO NỢ QUÁ HẠN")
    print("MãHĐơn | MSSV | MãPhòng | Tháng | TổngTiền | HạnNộp | SốNgàyQH")
    has_item = False
    for invoice in overdue:
        has_item = True
        overdue_days = _calc_overdue_days(invoice.due_date, today)
        print(
            f"{invoice.invoice_id} | {invoice.student_id} | {invoice.room_id} | "
            f"{invoice.month} | {invoice.total_fee} | {invoice.due_date} | {overdue_days}"
        )
    if not has_item:
        print("Không có hóa đơn nợ quá hạn.")


def print_occupancy_report(service):
    report = service.occupancy_report()
    print("\nTHỐNG KÊ TỶ LỆ LẤP ĐẦY THEO LOẠI PHÒNG")
    print(f"{'Loại':<12} {'Sức chứa':<22} {'Đang có':<15} {'Tỉ lệ':>10}")
    print("-" * 62)
    for item in report:
        suc_chua = f"{item.total_rooms}×{item.room_type} = {item.total_capacity} chỗ"
        dang_co = f"{item.occupied_people} người"
        print(
            f"{item.room_type} người{'':<5} {suc_chua:<22} {dang_co:<15} {item.fill_rate:>9.2f}%"
        )
