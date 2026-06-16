class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000
    
    @classmethod
    def change_transaction(cls,new):
      cls.transaction_fee = new

    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self.__account_name = account_name
        self.__balance = 0

    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self.__account_name

    @account_name.setter
    def account_name(self, new_account_name):
        self.__account_name = new_account_name

    @staticmethod
    def validate_account_number(account_number):
        if not account_number.isdigit():
            print("Vui lòng nhập số")
            return False
        elif len(account_number) != 10:
            print("Vui lòng nhập 10 ký tự")
            return False

        return True

    @staticmethod
    def display_info(current_account):
        print(f"""\n--- THÔNG TIN TÀI KHOẢN ---
    Ngân hàng: {BankAccount.bank_name}
    Số tài khoản: {current_account.account_number}
    Tên chủ tài khoản: {current_account.account_name}
    Số dư hiện tại: {current_account.balance} VND
    Phí giao dịch: {BankAccount.transaction_fee:,} VND """)

    def deposit(self, amount):
        self.__balance += amount
        return True

    def withdraw(self, amount):
        money = amount + BankAccount.transaction_fee
        if money > self.__balance:
            print("Số dư tài khoản k đủ !!")
            return False
        self.__balance -= money
        return True


current_account = None


# *** Chức năng 1: Mở tài khoản mới
def add_account():
    global current_account
    print("--- MỞ TÀI KHOẢN MỚI ---")
    number_account = input("Nhập số tài khoản 10 chữ số: ").strip()

    if not BankAccount.validate_account_number(number_account):
        return

    account_name = input("Nhập tên chủ tài khoản: ").strip().upper()

    current_account = BankAccount(number_account, account_name)

    print(f"""Mở tài khoản thành công!
        
Số tài khoản: {number_account}
Tên chủ tài khoản: {account_name}""")


# Chức năng 2: Xem thông tin tài khoản
def view_account():
    if current_account is None:
        print("\nHệ thống chưa có thông tin tài khoản")
        print("Vui lòng mở tài khoản ở " "Chức năng 1 trước.")
    else:
        BankAccount.display_info(current_account)


# Chức năng 3: Giao dịch Nạp / Rút tiền
def transaction():
    choice = input("""--- GIAO DỊCH NẠP / RÚT TIỀN ---
1. Nạp tiền
2. Rút tiền
Nhập lựa chọn: """)
    match choice:
        case "1":
            if current_account is None:
                print("Vui lòng chọn 1 để mở tài khoản")
                return
            transaction_money = int(input("Nhập số tiền giao dịch: "))
            current_account.deposit(transaction_money)

            print(f"Nạp tiền thành công {transaction_money:,}")
            print(f"Số dư hiện tại: {current_account.balance}")
        case "2":
            if current_account is None:
                print("Vui lòng chọn 1 để mở tài khoản")
                return

            transaction_money = int(input("Nhập số tiền giao dịch: "))

            check = current_account.withdraw(transaction_money)

            if check == False:
                print(
                    f"""Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch
Số dư mới: {current_account.balance} VND"""
                )
            else:
                print(f"Nạp tiền thành công {transaction_money:,}")
                print(f"Số dư hiện tại: {current_account.balance}")
        case _:
            print("Vui lòng chọn chức năng 1 hoặc 2 ")
            return


# Chức năng 4: Cập nhật Tên chủ tài khoản
def update_name():
  print("--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
  new_name = input("Nhập tên mới: ").strip().upper()
  
  if not new_name :
    print("Không đc để trống !!")
    return
  
  current_account.account_name = new_name
  
  print(f"Cập nhật thành công. Tên mới: {new_name}")
  
  
# Chức năng 5: Đổi phí giao dịch hệ thống (Quản trị viên)
def change():
  print("--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
  print(f"Phí giao dịch hiện tại {BankAccount.transaction_fee:,}")
  
  price_new = int(input("Nhập phí giao dịch mới: "))
  
  BankAccount.change_transaction(price_new)
  
  print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {price_new:,} VND")



def main():
    while True:
        choice = input("""\n===== VIETCOMBANK DIGIBANK SIMULATOR =====
    1. Mở tài khoản mới
    2. Xem thông tin tài khoản
    3. Giao dịch Nạp / Rút tiền
    4. Cập nhật Tên chủ tài khoản
    5. Đổi phí giao dịch hệ thống
    6. Thoát chương trình
==========================================
Chọn chức năng (1-6):  """)
        match choice:
            case "1":
                add_account()
            case "2":
                view_account()
            case "3":
                transaction()
            case "4":
                update_name()
            case "5":
                change()
            case "6":
                print("Thoát")
                break
            case _:
                print("""Cảm ơn bạn đã sử dụng phân mêm 
[Chương trình ket thúc]""")
                continue


if __name__ == "__main__":
    main()
