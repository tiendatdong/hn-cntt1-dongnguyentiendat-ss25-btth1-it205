class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self.account_name = account_name.upper().strip()
        self.__balance = 0

    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self._account_name

    @account_name.setter
    def account_name(self, new_name):
        if not new_name.strip():
            print("Tên tài khoản không được để trống")
            return
        self._account_name = new_name.strip().upper()

    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_transaction_fee(cls, new_fee):
        if new_fee <= 0:
            print("Phí giao dịch không được âm")
            return
        cls.transaction_fee = new_fee
        print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {new_fee:,} VND")

    def deposit(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return
        self.__balance += amount
        print(f"Nạp tiền thành công: +{amount:,} VND")
        print(f"Số dư mới: {self.__balance:,} VND")

    def withdraw(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return
        total = amount + BankAccount.transaction_fee
        if self.__balance < total:
            print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            print(f"Số dư mới: {self.__balance:,} VND")
            return
        self.__balance -= total
        print(f"Rút tiền thành công: -{amount:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")
        print(f"Số dư mới: {self.__balance:,} VND")

    def display_info(self):
        print("\n--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.__balance:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")


def main():
    current_account = None

    while True:
        print("\n===== VIETCOMBANK DIGIBANK SIMULATOR =====")
        print("1. Mở tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Giao dịch Nạp / Rút tiền")
        print("4. Cập nhật Tên chủ tài khoản")
        print("5. Đổi phí giao dịch hệ thống")
        print("6. Thoát chương trình")
        print("==========================================")
        choice = input("Chọn chức năng (1-6): ")

        if choice == "1":
            print("\n--- MỞ TÀI KHOẢN MỚI ---")
            acc_num = input("Nhập số tài khoản 10 chữ số: ")
            if not BankAccount.validate_account_number(acc_num):
                print("Số tài khoản không hợp lệ! Số tài khoản phải gồm đúng 10 chữ số.")
                continue
            acc_name = input("Nhập tên chủ tài khoản: ")
            current_account = BankAccount(acc_num, acc_name)
            print("Mở tài khoản thành công!")
            print(f"Số tài khoản: {current_account.account_number}")
            print(f"Tên chủ tài khoản: {current_account.account_name}")

        elif choice == "2":
            if not current_account:
                print("Hệ thống chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
                continue
            current_account.display_info()

        elif choice == "3":
            if not current_account:
                print("Hệ thống chưa có thông tin tài khoản.")
                continue
            print("\n--- GIAO DỊCH NẠP / RÚT TIỀN ---")
            print("1. Nạp tiền")
            print("2. Rút tiền")
            sub_choice = input("Chọn loại giao dịch (1-2): ")
            try:
                amount = int(input("Nhập số tiền giao dịch: "))
            except ValueError:
                print("Số tiền giao dịch phải là số nguyên!")
                continue
            if sub_choice == "1":
                current_account.deposit(amount)
            elif sub_choice == "2":
                current_account.withdraw(amount)
            else:
                print("Lựa chọn không hợp lệ!")

        elif choice == "4":
            if not current_account:
                print("Hệ thống chưa có thông tin tài khoản.")
                continue
            print("\n--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
            new_name = input("Nhập tên mới: ")
            current_account.account_name = new_name
            print(f"Cập nhật thành công. Tên mới: {current_account.account_name}")

        elif choice == "5":
            print("\n--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
            print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND")
            try:
                new_fee = int(input("Nhập phí giao dịch mới: "))
            except ValueError:
                print("Phí giao dịch không hợp lệ!")
                continue
            BankAccount.update_transaction_fee(new_fee)

        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập từ 1-6.")


if __name__ == "__main__":
    main()
