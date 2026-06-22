"""Module 2: Quản lý dữ liệu (lưu trữ file text).

Đọc/ghi dữ liệu giữa chương trình và các file .txt trong thư mục data.
"""

import os

from module1_dinhnghia import (
    LinkedList,
    Room,
    Student,
    Contract,
    UtilityBill,
    Invoice,
)


class TextRepository:
    def __init__(self, data_dir):
        self.data_dir = data_dir
        self.rooms_file = os.path.join(data_dir, "rooms.txt")
        self.students_file = os.path.join(data_dir, "students.txt")
        self.contracts_file = os.path.join(data_dir, "contracts.txt")
        self.utilities_file = os.path.join(data_dir, "utilities.txt")
        self.invoices_file = os.path.join(data_dir, "invoices.txt")
        self._ensure_files()

    def _ensure_files(self):
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
        self._ensure_file(self.rooms_file)
        self._ensure_file(self.students_file)
        self._ensure_file(self.contracts_file)
        self._ensure_file(self.utilities_file)
        self._ensure_file(self.invoices_file)
        self._ensure_default_rooms()

    @staticmethod
    def _ensure_file(path):
        if not os.path.exists(path):
            with open(path, "w", encoding="utf-8"):
                pass

    def _ensure_default_rooms(self):
        if os.path.getsize(self.rooms_file) == 0:
            with open(self.rooms_file, "w", encoding="utf-8") as file:
                room_num = 101
                while room_num <= 105:
                    file.write(f"{room_num}|4|2500000|0\n")
                    room_num += 1

                room_num = 201
                while room_num <= 210:
                    file.write(f"{room_num}|6|2000000|0\n")
                    room_num += 1

                room_num = 301
                while room_num <= 307:
                    file.write(f"{room_num}|8|1500000|0\n")
                    room_num += 1

    @staticmethod
    def _load_records(path, parser):
        items = LinkedList()
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                text = line.strip()
                if text == "":
                    continue
                obj = parser(text)
                if obj is not None:
                    items.append(obj)
        return items

    @staticmethod
    def _save_records(path, linked_list, serializer):
        with open(path, "w", encoding="utf-8") as file:
            current = linked_list.head
            while current is not None:
                file.write(serializer(current.value) + "\n")
                current = current.next

    def load_rooms(self):
        return self._load_records(self.rooms_file, Room.from_record)

    def save_rooms(self, linked_list):
        self._save_records(self.rooms_file, linked_list, lambda x: x.to_record())

    def load_students(self):
        return self._load_records(self.students_file, Student.from_record)

    def save_students(self, linked_list):
        self._save_records(self.students_file, linked_list, lambda x: x.to_record())

    def load_contracts(self):
        return self._load_records(self.contracts_file, Contract.from_record)

    def save_contracts(self, linked_list):
        self._save_records(self.contracts_file, linked_list, lambda x: x.to_record())

    def load_utilities(self):
        return self._load_records(self.utilities_file, UtilityBill.from_record)

    def save_utilities(self, linked_list):
        self._save_records(self.utilities_file, linked_list, lambda x: x.to_record())

    def load_invoices(self):
        return self._load_records(self.invoices_file, Invoice.from_record)

    def save_invoices(self, linked_list):
        self._save_records(self.invoices_file, linked_list, lambda x: x.to_record())
