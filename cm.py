# ************************* CashMemo SYSTEM ---- PYTHON PROJECT ******************************

from datetime import datetime
from copy import deepcopy

class Date:
    def __init__(self, day=None, month=None, year=None):
        if day is None or month is None or year is None:
            now = datetime.now()
            self.day = now.day
            self.month = now.month
            self.year = now.year
        else:
            self.day = day
            self.month = month
            self.year = year

    def __str__(self):
        return f"{self.day:02d}-{self.month:02d}-{self.year}"

    @staticmethod
    def from_input():
        day = int(input("Enter Day (DD): "))
        month = int(input("Enter Month (MM): "))
        year = int(input("Enter Year (YYYY): "))
        return Date(day, month, year)


class SaleLine:
    def __init__(self, serial=0, description="", quantity=0, rate=0.0):
        self.serial = serial
        self.description = description
        self.quantity = quantity
        self.rate = rate
        self.amount = self.quantity * self.rate

    def __str__(self):
        return f"{self.serial:>5} {self.description:<15} {self.quantity:>5} {self.rate:>10.2f} {self.amount:>12.2f}"

    @staticmethod
    def from_input():
        serial = int(input("Enter Serial Number: "))
        description = input("Enter Description: ")
        quantity = int(input("Enter Quantity: "))
        rate = float(input("Enter Rate: "))
        return SaleLine(serial, description, quantity, rate)


class CashMemo:
    next_receipt_number = 1

    @classmethod
    def initialize_receipt_number(cls, start=1):
        cls.next_receipt_number = start

    def __init__(self, date=None, customer_name="", customer_address=""):
        self.receipt_number = CashMemo.next_receipt_number
        CashMemo.next_receipt_number += 1
        self.sale_date = date if date else Date()
        self.customer_name = customer_name
        self.customer_address = customer_address
        self.sale_lines = []

    def add_sale_line(self, line):
        self.sale_lines.append(line)

    def calculate_total(self):
        return sum(line.amount for line in self.sale_lines)

    def __str__(self):
        lines = "\n".join(str(line) for line in self.sale_lines)
        total = self.calculate_total()
        return (
            "\n\t\t  CASH MEMO\n"
            "---------------------------------------------\n"
            f"Receipt No:     {self.receipt_number}\n"
            f"Date:           {self.sale_date}\n"
            f"Customer:       {self.customer_name}\n"
            f"Address:        {self.customer_address}\n"
            "---------------------------------------------\n"
            f"{'S.No.':>5} {'Description':<15} {'Qty':>5} {'Rate':>10} {'Amount':>12}\n"
            "---------------------------------------------\n"
            f"{lines}\n"
            "---------------------------------------------\n"
            f"{'Total Amount:':>40} {total:>12.2f}\n"
            "---------------------------------------------\n"
            "\t\tThank You!\n"
        )

    @staticmethod
    def from_input():
        name = input("Enter Customer Name: ")
        address = input("Enter Customer Address: ")
        date = Date.from_input()
        cm = CashMemo(date, name, address)

        num_items = int(input("Enter the number of items: "))
        for i in range(num_items):
            print(f"\nEnter details for item {i+1}:")
            item = SaleLine.from_input()
            cm.add_sale_line(item)

        return cm


# Main function
def main():
    CashMemo.initialize_receipt_number(1)
    cm = CashMemo.from_input()
    print(cm)


if __name__ == "__main__":
    main()

#SAMPLE OUTPUT
# Enter Customer Name: Mujtaba Raza
# Enter Customer Address: Lahore
# Enter Day (DD): 25
# Enter Month (MM): 08
# Enter Year (YYYY): 2025
# Enter the number of items: 5

# Enter details for item 1:
# Enter Serial Number: 1   
# Enter Description: Pen
# Enter Quantity: 5
# Enter Rate: 70

# Enter details for item 2:
# Enter Serial Number: 2
# Enter Description: Notebook
# Enter Quantity: 3
# Enter Rate: 120

# Enter details for item 3:
# Enter Serial Number: 3
# Enter Description: USB
# Enter Quantity: 2
# Enter Rate: 570

# Enter details for item 4:
# Enter Serial Number: 4
# Enter Description: Highlighter
# Enter Quantity: 4
# Enter Rate: 50

# Enter details for item 5:
# Enter Serial Number: 5
# Enter Description: Lead Pencil
# Enter Quantity: 12
# Enter Rate: 15

#                   CASH MEMO
# ---------------------------------------------
# Receipt No:     1
# Date:           25-08-2025
# Customer:       Mujtaba Raza
# Address:        Lahore
# ---------------------------------------------
# S.No. Description       Qty       Rate       Amount
# ---------------------------------------------
#     1 Pen                 5      70.00       350.00
#     2 Notebook            3     120.00       360.00
#     3 USB                 2     570.00      1140.00
#     4 Highlighter         4      50.00       200.00
#     5 Lead Pencil        12      15.00       180.00
# ---------------------------------------------
#                            Total Amount:      2230.00
# ---------------------------------------------
#                 Thank You!