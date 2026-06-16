class BankAccount:
    # --- Class Attributes ---
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number: str, account_name: str):
        self.account_number = account_number
        
        # Gọi qua setter để chuẩn hóa tên ngay khi khởi tạo
        self._account_name = ""
        self.account_name = account_name
        
        # Thuộc tính Private (Name mangling) chống thao túng trực tiếp
        self.__balance = 0

    # --- Properties (Encapsulation) ---
    @property
    def balance(self):
        """Getter cho thuộc tính balance - chỉ cho phép đọc, không cho gán trực tiếp."""
        return self.__balance

    @property
    def account_name(self):
        """Getter cho thuộc tính account_name."""
        return self._account_name

    @account_name.setter
    def account_name(self, name_input: str):
        """Setter cho account_name - xử lý Bẫy số 3 (Tên rỗng hoặc toàn dấu cách) 
        và tự động chuẩn hóa dữ liệu đầu vào thành chữ IN HOA.
        """
        cleaned_name = name_input.strip().upper()
        if not cleaned_name:
            print("Tên tài khoản không được để trống")
            return
        self._account_name = cleaned_name

    # --- Class & Static Methods ---
    @staticmethod
    def validate_account_number(account_number: str) -> bool:
        """Kiểm tra số tài khoản: phải gồm đúng 10 ký tự số."""
        return account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_transaction_fee(cls, new_fee: int):
        """Cập nhật phí giao dịch áp dụng chung cho toàn hệ thống."""
        if new_fee < 0:
            print("Phí giao dịch không được âm")
            print(f"Phí giao dịch hiện tại vẫn là {cls.transaction_fee:,} VND")
            return
        cls.transaction_fee = new_fee
        print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {new_fee:,} VND")

    # --- Instance Methods ---
    def deposit(self, amount: int):
        """Nạp tiền vào tài khoản - Xử lý Bẫy số 1."""
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return
        self.__balance += amount
        print(f"Nạp tiền thành công: +{amount:,} VND")
        print(f"Số dư mới: {self.__balance:,} VND")

    def withdraw(self, amount: int):
        """Rút tiền khỏi tài khoản - Xử lý Bẫy số 1 và Bẫy số 2 (Số dư không đủ)."""
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return
            
        total_deduction = amount + self.transaction_fee
        if self.__balance < total_deduction:
            print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            print(f"Số dư mới: {self.__balance:,} VND")
            return
            
        self.__balance -= total_deduction
        print(f"Rút tiền thành công: -{amount:,} VND")
        print(f"Phí giao dịch: {self.transaction_fee:,} VND")
        print(f"Số dư mới: {self.__balance:,} VND")

    def display_info(self):
        """In ra thông tin tài khoản hiện tại."""
        print(f"Ngân hàng: {self.bank_name}")
        print(f"Số tài khoản: {self.account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.__balance:,} VND")
        print(f"Phí giao dịch: {self.transaction_fee:,} VND")


def main():
    """Hàm điều khiển luồng chính cho giao diện CLI."""
    current_account = None

    while True:
        choice = input('''
===== VIETCOMBANK DIGIBANK SIMULATOR =====
1. Mở tài khoản mới
2. Xem thông tin tài khoản
3. Giao dịch Nạp / Rút tiền
4. Cập nhật Tên chủ tài khoản
5. Đổi phí giao dịch hệ thống
6. Thoát chương trình
==========================================
Chọn chức năng (1-6): ''').strip()

        if not choice.isdigit():
            print("Vui lòng nhập một số hợp lệ từ 1 đến 6.")
            continue

        match int(choice):
            case 1:
                print("\n--- MỞ TÀI KHOẢN MỚI ---")
                while True:
                    acc_num = input("Nhập số tài khoản 10 chữ số: ").strip()
                    if BankAccount.validate_account_number(acc_num):
                        break
                    print("Số tài khoản không hợp lệ!")
                    print("Số tài khoản phải gồm đúng 10 chữ số.")
                    
                acc_name = input("Nhập tên chủ tài khoản: ")
                current_account = BankAccount(acc_num, acc_name)
                
                # Kiểm tra lại xem việc gán tên có thành công hay bị rỗng
                if current_account.account_name == "":
                    # Nếu tên bị rỗng ở bước khởi tạo, ta hủy đối tượng để ép nhập lại sau
                    current_account = None
                    continue
                    
                print("Mở tài khoản thành công!")
                print(f"Số tài khoản: {current_account.account_number}")
                print(f"Tên chủ tài khoản: {current_account.account_name}")

            case 2:
                print("\n--- THÔNG TIN TÀI KHOẢN ---")
                # Bẫy 4: Thao tác khi đối tượng chưa được khởi tạo
                if current_account is None:
                    print("Hệ thống chưa có thông tin tài khoản")
                    print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                else:
                    current_account.display_info()

            case 3:
                print("\n--- GIAO DỊCH NẠP / RÚT TIỀN ---")
                # Bẫy 4: Thao tác khi đối tượng chưa được khởi tạo
                if current_account is None:
                    print("Hệ thống chưa có thông tin tài khoản")
                    print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                    continue

                print("1. Nạp tiền")
                print("2. Rút tiền")
                tx_type = input("Chọn loại giao dịch (1-2): ").strip()

                if tx_type not in ["1", "2"]:
                    print("Lựa chọn loại giao dịch không hợp lệ.")
                    continue

                try:
                    amount = int(input("Nhập số tiền giao dịch: ").strip())
                except ValueError:
                    print("Vui lòng nhập một số nguyên hợp lệ.")
                    continue

                if tx_type == "1":
                    current_account.deposit(amount)
                else:
                    current_account.withdraw(amount)

            case 4:
                print("\n--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
                # Bẫy 4: Thao tác khi đối tượng chưa được khởi tạo
                if current_account is None:
                    print("Hệ thống chưa có thông tin tài khoản")
                    print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                    continue

                new_name = input("Nhập tên mới: ").strip()
                old_name = current_account.account_name
                
                # Gọi đến phương thức setter
                current_account.account_name = new_name
                
                # Nếu cập nhật thành công (tên mới khác tên cũ hoặc không bị chặn rỗng)
                if current_account.account_name != old_name and current_account.account_name != "":
                    print(f"Cập nhật thành công. Tên mới: {current_account.account_name}")

            case 5:
                print("\n--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
                print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND")
                try:
                    new_fee = int(input("Nhập phí giao dịch mới: ").strip())
                    # Gọi Class Method thông qua Tên lớp để áp dụng toàn hệ thống
                    BankAccount.update_transaction_fee(new_fee)
                except ValueError:
                    print("Vui lòng nhập số tiền hợp lệ.")

            case 6:
                print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
                break

            case _:
                print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 6.")


if __name__ == "__main__":
    main()