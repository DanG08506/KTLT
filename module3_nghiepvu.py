"""Module 3: Xử lý nghiệp vụ cốt lõi.

Chứa lớp DormService với toàn bộ logic: thêm phòng/sinh viên, đăng ký,
gia hạn, chuyển phòng, ghi điện nước, tạo hóa đơn, thống kê, tính phí.
"""

from module1_dinhnghia import (
    ELECTRIC_RATE_TIER_1,
    WATER_RATE_0_10,
    WATER_RATE_11_20,
    WATER_RATE_21_30,
    WATER_RATE_ABOVE_30,
    LinkedList,
    linear_search,
    insertion_sort,
    date_to_comparable,
    starts_with,
    substring_from,
    is_number,
    to_int,
    pad_number,
    Student,
    Contract,
    UtilityBill,
    Invoice,
    RoomTypeStat,
)


class DormService:
    def __init__(self, repository):
        self.repository = repository
        self.rooms = repository.load_rooms()
        self.students = repository.load_students()
        self.contracts = repository.load_contracts()
        self.utilities = repository.load_utilities()
        self.invoices = repository.load_invoices()

    def save_all(self):
        self.repository.save_rooms(self.rooms)
        self.repository.save_students(self.students)
        self.repository.save_contracts(self.contracts)
        self.repository.save_utilities(self.utilities)
        self.repository.save_invoices(self.invoices)

    def add_student(self, student_id, full_name, class_name, priority_type, phone):
        existed = linear_search(self.students, lambda s: s.student_id == student_id)
        if existed is not None:
            return False, "MSSV đã tồn tại"
        normalized_priority = self._normalize_priority_type(priority_type)
        if normalized_priority is None:
            return False, "Diện chính sách (Ưu tiên) chỉ nhận: Có hoặc Không"
        self.students.append(
            Student(student_id, full_name, class_name, normalized_priority, phone)
        )
        return True, "Thêm sinh viên thành công"

    def register_room(self, student_id, room_id, start_date, end_date):
        student = linear_search(self.students, lambda s: s.student_id == student_id)
        if student is None:
            return False, "Không tìm thấy sinh viên"

        room = linear_search(self.rooms, lambda r: r.room_id == room_id)
        if room is None:
            return False, "Không tìm thấy phòng"
        if not room.has_slot():
            return False, "Phòng đã hết chỗ"

        active_contract = linear_search(
            self.contracts, lambda c: c.student_id == student_id and c.is_active()
        )
        if active_contract is not None:
            return False, "Sinh viên đã có hợp đồng đang hoạt động"

        contract_id = self._next_id("CT", self.contracts, lambda c: c.contract_id)
        self.contracts.append(Contract(contract_id, student_id, room_id, start_date, end_date, "1"))
        room.increase_occupancy()
        return True, "Đăng ký phòng thành công"

    def renew_contract(self, contract_id, new_end_date):
        contract = linear_search(self.contracts, lambda c: c.contract_id == contract_id and c.is_active())
        if contract is None:
            return False, "Không tìm thấy hợp đồng còn hiệu lực"
        if self._date_to_int(new_end_date) <= self._date_to_int(contract.end_date):
            return False, "Ngày kết thúc mới phải lớn hơn ngày kết thúc hiện tại"
        contract.end_date = new_end_date
        return True, "Gia hạn hợp đồng thành công"

    def transfer_room(self, student_id, new_room_id):
        contract = linear_search(
            self.contracts, lambda c: c.student_id == student_id and c.is_active()
        )
        if contract is None:
            return False, "Sinh viên không có hợp đồng đang hoạt động"

        old_room = linear_search(self.rooms, lambda r: r.room_id == contract.room_id)
        new_room = linear_search(self.rooms, lambda r: r.room_id == new_room_id)
        if new_room is None:
            return False, "Phòng mới không tồn tại"
        if contract.room_id == new_room_id:
            return False, "Phòng mới trùng phòng hiện tại"
        if not new_room.has_slot():
            return False, "Phòng mới đã hết chỗ"
        if old_room is None:
            return False, "Dữ liệu phòng cũ bị thiếu"

        old_room.decrease_occupancy()
        new_room.increase_occupancy()
        contract.room_id = new_room_id
        return True, "Chuyển phòng thành công"

    def record_utility(
        self, room_id, month, electric_start, electric_end, water_start, water_end
    ):
        room = linear_search(self.rooms, lambda r: r.room_id == room_id)
        if room is None:
            return False, "Không tìm thấy phòng"

        electric_start = int(electric_start)
        electric_end = int(electric_end)
        water_start = int(water_start)
        water_end = int(water_end)

        if electric_end < electric_start or water_end < water_start:
            return False, "Chỉ số cuối phải lớn hơn hoặc bằng chỉ số đầu"

        electric_usage = electric_end - electric_start
        water_usage = water_end - water_start
        electric_fee = self.calculate_electric_fee(electric_usage)
        water_fee = self.calculate_water_fee(water_usage)

        existed = linear_search(
            self.utilities, lambda u: u.room_id == room_id and u.month == month
        )
        if existed is None:
            bill_id = self._next_id("UT", self.utilities, lambda u: u.bill_id)
            self.utilities.append(
                UtilityBill(
                    bill_id,
                    room_id,
                    month,
                    electric_start,
                    electric_end,
                    water_start,
                    water_end,
                    electric_fee,
                    water_fee,
                )
            )
        else:
            existed.electric_start = electric_start
            existed.electric_end = electric_end
            existed.water_start = water_start
            existed.water_end = water_end
            existed.electric_fee = electric_fee
            existed.water_fee = water_fee

        return True, "Ghi chỉ số điện nước thành công"

    def generate_monthly_invoices(self, month, due_date):
        created_count = 0
        current = self.contracts.head
        while current is not None:
            contract = current.value
            if contract.is_active():
                room = linear_search(self.rooms, lambda r: r.room_id == contract.room_id)
                if room is not None:
                    utility = linear_search(
                        self.utilities, lambda u: u.room_id == room.room_id and u.month == month
                    )
                    utility_share = 0
                    if utility is not None and room.occupied_count > 0:
                        utility_share = utility.total_fee() // room.occupied_count

                    existed = linear_search(
                        self.invoices,
                        lambda i: i.month == month and i.student_id == contract.student_id,
                    )
                    if existed is None:
                        invoice_id = self._next_id("IV", self.invoices, lambda i: i.invoice_id)
                        self.invoices.append(
                            Invoice(
                                invoice_id,
                                month,
                                contract.student_id,
                                room.room_id,
                                room.unit_price,
                                utility_share,
                                due_date,
                                "0",
                            )
                        )
                        created_count += 1
                    else:
                        existed.room_id = room.room_id
                        existed.room_fee = room.unit_price
                        existed.utility_fee = utility_share
                        existed.total_fee = existed.room_fee + existed.utility_fee
                        existed.due_date = due_date
            current = current.next
        return True, f"Đã tạo/cập nhật hóa đơn cho {created_count} sinh viên"

    def pay_invoice(self, invoice_id):
        invoice = linear_search(self.invoices, lambda i: i.invoice_id == invoice_id)
        if invoice is None:
            return False, "Không tìm thấy hóa đơn"
        invoice.paid_flag = "1"
        return True, "Đã cập nhật trạng thái đã thanh toán"

    def get_overdue_invoices(self, current_date):
        result = LinkedList()
        current = self.invoices.head
        now_value = self._date_to_int(current_date)
        while current is not None:
            invoice = current.value
            if (not invoice.is_paid()) and self._date_to_int(invoice.due_date) < now_value:
                result.append(invoice)
            current = current.next
        return insertion_sort(result, lambda i: self._date_to_int(i.due_date), reverse=False)

    def occupancy_report(self):
        total_4 = 0
        empty_4 = 0
        rented_4 = 0
        occupied_people_4 = 0
        capacity_4 = 0

        total_6 = 0
        empty_6 = 0
        rented_6 = 0
        occupied_people_6 = 0
        capacity_6 = 0

        total_8 = 0
        empty_8 = 0
        rented_8 = 0
        occupied_people_8 = 0
        capacity_8 = 0

        current = self.rooms.head
        while current is not None:
            room = current.value
            if room.room_type == 4:
                total_4 += 1
                occupied_people_4 += room.occupied_count
                capacity_4 += room.max_capacity
                if room.occupied_count == 0:
                    empty_4 += 1
                else:
                    rented_4 += 1
            elif room.room_type == 6:
                total_6 += 1
                occupied_people_6 += room.occupied_count
                capacity_6 += room.max_capacity
                if room.occupied_count == 0:
                    empty_6 += 1
                else:
                    rented_6 += 1
            elif room.room_type == 8:
                total_8 += 1
                occupied_people_8 += room.occupied_count
                capacity_8 += room.max_capacity
                if room.occupied_count == 0:
                    empty_8 += 1
                else:
                    rented_8 += 1
            current = current.next

        report = LinkedList()
        report.append(
            RoomTypeStat(
                4, total_4, empty_4, rented_4,
                self._compute_fill_rate(capacity_4, occupied_people_4),
                capacity_4, occupied_people_4
            )
        )
        report.append(
            RoomTypeStat(
                6, total_6, empty_6, rented_6,
                self._compute_fill_rate(capacity_6, occupied_people_6),
                capacity_6, occupied_people_6
            )
        )
        report.append(
            RoomTypeStat(
                8, total_8, empty_8, rented_8,
                self._compute_fill_rate(capacity_8, occupied_people_8),
                capacity_8, occupied_people_8
            )
        )
        return report

    @staticmethod
    def calculate_electric_fee(kwh):
        if kwh <= 0:
            return 0
        return kwh * ELECTRIC_RATE_TIER_1

    @staticmethod
    def calculate_water_fee(m3):
        if m3 <= 0:
            return 0
        fee = 0
        remain = m3
        use1 = 10 if remain >= 10 else remain
        fee += use1 * WATER_RATE_0_10
        remain -= use1
        if remain <= 0:
            return fee

        use2 = 10 if remain >= 10 else remain
        fee += use2 * WATER_RATE_11_20
        remain -= use2
        if remain <= 0:
            return fee

        use3 = 10 if remain >= 10 else remain
        fee += use3 * WATER_RATE_21_30
        remain -= use3
        if remain <= 0:
            return fee

        fee += remain * WATER_RATE_ABOVE_30
        return fee

    @staticmethod
    def _compute_fill_rate(total_rooms, rented_rooms):
        if total_rooms <= 0:
            return 0.0
        return (rented_rooms * 100.0) / total_rooms

    @staticmethod
    def _next_id(prefix, linked_list, getter):
        max_num = 0
        current = linked_list.head
        while current is not None:
            key = getter(current.value)
            if starts_with(key, prefix):
                num_str = substring_from(key, len(prefix))
                if is_number(num_str):
                    num = to_int(num_str)
                    if num > max_num:
                        max_num = num
            current = current.next
        return prefix + pad_number(max_num + 1, 4)

    @staticmethod
    def _date_to_int(date_text):
        return date_to_comparable(date_text)

    @staticmethod
    def _normalize_priority_type(priority_type):
        normalized = priority_type.strip().lower()
        if normalized == "có" or normalized == "co":
            return "Có"
        if normalized == "không" or normalized == "khong":
            return "Không"
        return None
