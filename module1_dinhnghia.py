"""Module 1: Định nghĩa cấu trúc dữ liệu và các đối tượng.

Bao gồm:
- Hằng số đơn giá điện nước.
- Tiện ích chuỗi/số tự cài (thay cho int(), .isdigit(), .startswith()...).
- Cấu trúc dữ liệu tự cài: Node, LinkedList, tìm kiếm, sắp xếp, tách chuỗi.
- Xử lý ngày tháng tự cài (thay cho thư viện datetime).
- Các lớp đối tượng: Room, Student, Contract, UtilityBill, Invoice,
  RoomTypeStat.
"""


# ============================================================
# 1. HẰNG SỐ ĐƠN GIÁ ĐIỆN NƯỚC
# ============================================================
ELECTRIC_RATE_TIER_1 = 3500
WATER_RATE_0_10 = 8500
WATER_RATE_11_20 = 9900
WATER_RATE_21_30 = 16000
WATER_RATE_ABOVE_30 = 27000


# ============================================================
# 2. TIỆN ÍCH CHUỖI / SỐ TỰ CÀI
# ============================================================
def _digit_value(character):
    if character == "0":
        return 0
    if character == "1":
        return 1
    if character == "2":
        return 2
    if character == "3":
        return 3
    if character == "4":
        return 4
    if character == "5":
        return 5
    if character == "6":
        return 6
    if character == "7":
        return 7
    if character == "8":
        return 8
    if character == "9":
        return 9
    return -1


def _digit_to_char(digit):
    if digit == 0:
        return "0"
    if digit == 1:
        return "1"
    if digit == 2:
        return "2"
    if digit == 3:
        return "3"
    if digit == 4:
        return "4"
    if digit == 5:
        return "5"
    if digit == 6:
        return "6"
    if digit == 7:
        return "7"
    if digit == 8:
        return "8"
    return "9"


def is_number(text):
    if len(text) == 0:
        return False
    position = 0
    while position < len(text):
        if _digit_value(text[position]) < 0:
            return False
        position += 1
    return True


def to_int(text):
    value = 0
    position = 0
    while position < len(text):
        value = value * 10 + _digit_value(text[position])
        position += 1
    return value


def starts_with(text, prefix):
    if len(prefix) > len(text):
        return False
    position = 0
    while position < len(prefix):
        if text[position] != prefix[position]:
            return False
        position += 1
    return True


def substring_from(text, start):
    result = ""
    position = start
    while position < len(text):
        result += text[position]
        position += 1
    return result


def pad_number(number, width):
    text = ""
    if number == 0:
        text = "0"
    else:
        value = number
        while value > 0:
            digit = value % 10
            text = _digit_to_char(digit) + text
            value = value // 10
    while len(text) < width:
        text = "0" + text
    return text


# ============================================================
# 3. CẤU TRÚC DỮ LIỆU TỰ CÀI
# ============================================================
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def append(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1

    def find(self, predicate):
        current = self.head
        while current is not None:
            if predicate(current.value):
                return current.value
            current = current.next
        return None

    def get(self, index):
        current = self.head
        position = 0
        while current is not None:
            if position == index:
                return current.value
            position += 1
            current = current.next
        return None

    def __iter__(self):
        current = self.head
        while current is not None:
            yield current.value
            current = current.next

    def __len__(self):
        return self.size


def split_fields(text, delimiter="|"):
    fields = LinkedList()
    buffer = ""
    position = 0
    while position < len(text):
        character = text[position]
        if character == delimiter:
            fields.append(buffer)
            buffer = ""
        else:
            buffer += character
        position += 1
    fields.append(buffer)
    return fields


def linear_search(linked_list, predicate):
    current = linked_list.head
    while current is not None:
        if predicate(current.value):
            return current.value
        current = current.next
    return None


def insertion_sort(linked_list, key_func, reverse=False):
    sorted_list = LinkedList()
    current = linked_list.head
    while current is not None:
        _insert_sorted(sorted_list, current.value, key_func, reverse)
        current = current.next
    return sorted_list


def _insert_sorted(linked_list, value, key_func, reverse):
    node_key = key_func(value)
    prev = None
    current = linked_list.head
    while current is not None:
        current_key = key_func(current.value)
        should_break = node_key > current_key if reverse else node_key < current_key
        if should_break:
            break
        prev = current
        current = current.next

    new_node = Node(value)
    if prev is None:
        new_node.next = linked_list.head
        linked_list.head = new_node
        if linked_list.tail is None:
            linked_list.tail = new_node
    else:
        new_node.next = prev.next
        prev.next = new_node
        if prev == linked_list.tail:
            linked_list.tail = new_node
    linked_list.size += 1


# ============================================================
# 4. XỬ LÝ NGÀY THÁNG TỰ CÀI (thay datetime)
# ============================================================
class Date:
    def __init__(self, day, month, year):
        self.day = day
        self.month = month
        self.year = year


def _is_leap_year(year):
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    return year % 4 == 0


def _days_in_month(month, year):
    if (month == 1 or month == 3 or month == 5 or month == 7
            or month == 8 or month == 10 or month == 12):
        return 31
    if month == 4 or month == 6 or month == 9 or month == 11:
        return 30
    if month == 2:
        return 29 if _is_leap_year(year) else 28
    return 0


def _is_valid_date(day, month, year):
    if year < 1 or month < 1 or month > 12:
        return False
    if day < 1 or day > _days_in_month(month, year):
        return False
    return True


def parse_date(text):
    parts = split_fields(text.strip(), "-")
    if len(parts) < 3:
        return None
    day_text = parts.get(0)
    month_text = parts.get(1)
    year_text = parts.get(2)
    if not is_number(day_text) or not is_number(month_text) or not is_number(year_text):
        return None
    day = to_int(day_text)
    month = to_int(month_text)
    year = to_int(year_text)
    if not _is_valid_date(day, month, year):
        return None
    return Date(day, month, year)


def date_to_comparable(text):
    date = parse_date(text)
    if date is None:
        return 0
    return date.year * 10000 + date.month * 100 + date.day


def _date_to_ordinal(date):
    total_days = 0
    year = 1
    while year < date.year:
        total_days += 366 if _is_leap_year(year) else 365
        year += 1
    month = 1
    while month < date.month:
        total_days += _days_in_month(month, date.year)
        month += 1
    total_days += date.day - 1
    return total_days


def days_between(start_text, end_text):
    start_date = parse_date(start_text)
    end_date = parse_date(end_text)
    if start_date is None or end_date is None:
        return 0
    return _date_to_ordinal(end_date) - _date_to_ordinal(start_date)


# ============================================================
# 5. CÁC LỚP ĐỐI TƯỢNG
# ============================================================
class Room:
    def __init__(self, room_id, room_type, unit_price, occupied_count=0):
        self.room_id = room_id
        self.room_type = int(room_type)
        self.unit_price = int(unit_price)
        self.max_capacity = int(room_type)
        self.occupied_count = int(occupied_count)
        self.status = "còn chỗ" if self.occupied_count < self.max_capacity else "hết chỗ"

    def has_slot(self):
        return self.occupied_count < self.max_capacity

    def increase_occupancy(self):
        self.occupied_count += 1
        self.status = "còn chỗ" if self.occupied_count < self.max_capacity else "hết chỗ"

    def decrease_occupancy(self):
        if self.occupied_count > 0:
            self.occupied_count -= 1
        self.status = "còn chỗ" if self.occupied_count < self.max_capacity else "hết chỗ"

    def to_record(self):
        return f"{self.room_id}|{self.room_type}|{self.unit_price}|{self.occupied_count}"

    @staticmethod
    def from_record(line):
        parts = split_fields(line.strip(), "|")
        if len(parts) < 4:
            return None
        return Room(parts.get(0), parts.get(1), parts.get(2), parts.get(3))


class Student:
    def __init__(self, student_id, full_name, class_name, priority_type, phone):
        self.student_id = student_id
        self.full_name = full_name
        self.class_name = class_name
        self.priority_type = priority_type
        self.phone = phone

    def to_record(self):
        return (
            f"{self.student_id}|{self.full_name}|{self.class_name}|"
            f"{self.priority_type}|{self.phone}"
        )

    @staticmethod
    def from_record(line):
        parts = split_fields(line.strip(), "|")
        if len(parts) < 5:
            return None
        return Student(parts.get(0), parts.get(1), parts.get(2), parts.get(3), parts.get(4))


class Contract:
    def __init__(self, contract_id, student_id, room_id, start_date, end_date, active_flag="1"):
        self.contract_id = contract_id
        self.student_id = student_id
        self.room_id = room_id
        self.start_date = start_date
        self.end_date = end_date
        self.active_flag = active_flag

    def is_active(self):
        return self.active_flag == "1"

    def to_record(self):
        return (
            f"{self.contract_id}|{self.student_id}|{self.room_id}|"
            f"{self.start_date}|{self.end_date}|{self.active_flag}"
        )

    @staticmethod
    def from_record(line):
        parts = split_fields(line.strip(), "|")
        if len(parts) < 6:
            return None
        return Contract(
            parts.get(0), parts.get(1), parts.get(2),
            parts.get(3), parts.get(4), parts.get(5),
        )


class UtilityBill:
    def __init__(
        self,
        bill_id,
        room_id,
        month,
        electric_start,
        electric_end,
        water_start,
        water_end,
        electric_fee,
        water_fee,
    ):
        self.bill_id = bill_id
        self.room_id = room_id
        self.month = month
        self.electric_start = int(electric_start)
        self.electric_end = int(electric_end)
        self.water_start = int(water_start)
        self.water_end = int(water_end)
        self.electric_fee = int(electric_fee)
        self.water_fee = int(water_fee)

    def total_fee(self):
        return self.electric_fee + self.water_fee

    def to_record(self):
        return (
            f"{self.bill_id}|{self.room_id}|{self.month}|{self.electric_start}|"
            f"{self.electric_end}|{self.water_start}|{self.water_end}|"
            f"{self.electric_fee}|{self.water_fee}"
        )

    @staticmethod
    def from_record(line):
        parts = split_fields(line.strip(), "|")
        if len(parts) < 9:
            return None
        return UtilityBill(
            parts.get(0),
            parts.get(1),
            parts.get(2),
            parts.get(3),
            parts.get(4),
            parts.get(5),
            parts.get(6),
            parts.get(7),
            parts.get(8),
        )


class Invoice:
    def __init__(
        self,
        invoice_id,
        month,
        student_id,
        room_id,
        room_fee,
        utility_fee,
        due_date,
        paid_flag="0",
    ):
        self.invoice_id = invoice_id
        self.month = month
        self.student_id = student_id
        self.room_id = room_id
        self.room_fee = int(room_fee)
        self.utility_fee = int(utility_fee)
        self.total_fee = self.room_fee + self.utility_fee
        self.due_date = due_date
        self.paid_flag = paid_flag

    def is_paid(self):
        return self.paid_flag == "1"

    def to_record(self):
        return (
            f"{self.invoice_id}|{self.month}|{self.student_id}|{self.room_id}|"
            f"{self.room_fee}|{self.utility_fee}|{self.total_fee}|{self.due_date}|{self.paid_flag}"
        )

    @staticmethod
    def from_record(line):
        parts = split_fields(line.strip(), "|")
        if len(parts) < 9:
            return None
        return Invoice(
            parts.get(0),
            parts.get(1),
            parts.get(2),
            parts.get(3),
            parts.get(4),
            parts.get(5),
            parts.get(7),
            parts.get(8),
        )


class RoomTypeStat:
    def __init__(self, room_type, total_rooms, empty_rooms, rented_rooms, fill_rate,
                 total_capacity=0, occupied_people=0):
        self.room_type = room_type
        self.total_rooms = total_rooms
        self.empty_rooms = empty_rooms
        self.rented_rooms = rented_rooms
        self.fill_rate = fill_rate
        self.total_capacity = total_capacity
        self.occupied_people = occupied_people
