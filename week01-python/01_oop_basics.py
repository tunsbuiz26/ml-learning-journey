class BankAccount:
    # ═══════════════════════════════════════════════
    # PHẦN 1 — Class cơ bản
    # ═══════════════════════════════════════════════
    def __init__(self, owner, account_number, balance):
        self.owner = owner
        self.account_number = account_number
        self._balance = balance
        self.transaction_history = []

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Số tiền nạp phải lớn hơn 0")
        self._balance += amount
        self.transaction_history.append({
            "type": "deposit",
            "amount": amount,
            "balance_after": self._balance
        })

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Số tiền rút phải lớn hơn 0")
        if amount > self._balance:
            raise ValueError(f"Số dư không đủ. Hiện có: {self._balance:,.0f} VNĐ")
        self._balance -= amount
        self.transaction_history.append({
            "type": "withdraw",
            "amount": amount,
            "balance_after": self._balance
        })

    def get_balance(self):
        return self._balance

    # ═══════════════════════════════════════════════
    # PHẦN 2 — Magic Methods
    # ═══════════════════════════════════════════════
    def __str__(self):
        # Gọi khi print(acc) — dành cho người dùng đọc
        return (
            f"╔══════════════════════════════╗\n"
            f"  Chủ tài khoản : {self.owner}\n"
            f"  Số tài khoản  : {self.account_number}\n"
            f"  Số dư         : {self._balance:,.0f} VNĐ\n"
            f"  Số giao dịch  : {len(self.transaction_history)}\n"
            f"╚══════════════════════════════╝"
        )

    def __repr__(self):
        # Gọi khi debug trong Jupyter/REPL — dành cho developer
        return (
            f"BankAccount("
            f"owner='{self.owner}', "
            f"account_number='{self.account_number}', "
            f"balance={self._balance})"
        )

    def __len__(self):
        # len(acc) → trả về số lần giao dịch
        return len(self.transaction_history)

    def __eq__(self, other):
        # acc1 == acc2 → so sánh theo account_number
        if not isinstance(other, BankAccount):
            return False
        return self.account_number == other.account_number

    # ═══════════════════════════════════════════════
    # PHẦN 4 — Property & Encapsulation
    # ═══════════════════════════════════════════════
    @property
    def balance(self):
        # Đọc balance từ ngoài: acc.balance
        return self._balance

    @balance.setter
    def balance(self, value):
        # Không cho set balance âm
        if value < 0:
            raise ValueError("Số dư không được âm")
        self._balance = value

    # ═══════════════════════════════════════════════
    # PHẦN 5 — Class Method & Static Method
    # ═══════════════════════════════════════════════
    @classmethod
    def from_dict(cls, data: dict):
        # Tạo account từ dictionary
        # cls = BankAccount (hoặc class con nếu gọi từ class con)
        return cls(
            owner=data["owner"],
            account_number=data["account_number"],
            balance=data["balance"]
        )

    @staticmethod
    def validate_amount(amount) -> bool:
        # Kiểm tra số tiền hợp lệ — không cần self hay cls
        if not isinstance(amount, (int, float)):
            return False
        return amount > 0


# ═══════════════════════════════════════════════════
# PHẦN 3 — Inheritance
# ═══════════════════════════════════════════════════
class SavingsAccount(BankAccount):
    """Tài khoản tiết kiệm — có thêm lãi suất"""

    def __init__(self, owner, account_number, balance, interest_rate):
        super().__init__(owner, account_number, balance)
        self.interest_rate = interest_rate

    def apply_interest(self) -> float:
        """Cộng lãi vào tài khoản, trả về số tiền lãi nhận được"""
        interest = self._balance * self.interest_rate
        self._balance += interest
        self.transaction_history.append({
            "type": "interest",
            "amount": interest,
            "balance_after": self._balance
        })
        return interest

    def __str__(self):
        # Override __str__ của class cha, thêm thông tin lãi suất
        base = super().__str__()
        return base + f"\n  Lãi suất      : {self.interest_rate * 100:.1f}%"


class PremiumAccount(BankAccount):
    """Tài khoản premium — có thêm hạn mức tín dụng"""

    def __init__(self, owner, account_number, balance, credit_limit):
        super().__init__(owner, account_number, balance)
        self.credit_limit = credit_limit

    def withdraw(self, amount):
        # Override withdraw — cho phép rút vượt balance nhưng không vượt credit_limit
        if amount <= 0:
            raise ValueError("Số tiền rút phải lớn hơn 0")
        if amount > self._balance + self.credit_limit:
            raise ValueError(
                f"Vượt quá hạn mức. "
                f"Tối đa có thể rút: {self._balance + self.credit_limit:,.0f} VNĐ"
            )
        self._balance -= amount
        self.transaction_history.append({
            "type": "withdraw",
            "amount": amount,
            "balance_after": self._balance
        })

    def __str__(self):
        base = super().__str__()
        return base + f"\n  Hạn mức tín dụng: {self.credit_limit:,.0f} VNĐ"


# ═══════════════════════════════════════════════════
# PHẦN 6 — Chạy thử tổng hợp
# ═══════════════════════════════════════════════════
if __name__ == "__main__":

    print("=" * 50)
    print("PHẦN 1 + 2: BankAccount cơ bản")
    print("=" * 50)
    acc1 = BankAccount("Nguyen Van A", "MB001", 1_000_000)
    acc1.deposit(500_000)
    acc1.withdraw(200_000)
    print(acc1)                        # __str__
    print(repr(acc1))                  # __repr__
    print(f"Số giao dịch: {len(acc1)}")  # __len__

    print("\n" + "=" * 50)
    print("PHẦN 2: So sánh __eq__")
    print("=" * 50)
    acc_clone = BankAccount("Nguyen Van A", "MB001", 999)
    print(f"acc1 == acc_clone: {acc1 == acc_clone}")  # True (cùng account_number)
    acc2 = BankAccount("Tran Thi B", "MB002", 500_000)
    print(f"acc1 == acc2: {acc1 == acc2}")             # False

    print("\n" + "=" * 50)
    print("PHẦN 3: SavingsAccount")
    print("=" * 50)
    acc_saving = SavingsAccount("Tran Thi B", "MB002", 5_000_000, 0.05)
    interest = acc_saving.apply_interest()
    print(f"Tiền lãi nhận: {interest:,.0f} VNĐ")
    print(acc_saving)

    print("\n" + "=" * 50)
    print("PHẦN 3: PremiumAccount")
    print("=" * 50)
    acc_premium = PremiumAccount("Le Van C", "MB003", 2_000_000, 10_000_000)
    acc_premium.withdraw(5_000_000)    # vượt balance nhưng trong credit limit
    print(acc_premium)
    try:
        acc_premium.withdraw(999_999_999)  # vượt cả credit limit
    except ValueError as e:
        print(f"Lỗi: {e}")

    print("\n" + "=" * 50)
    print("PHẦN 4: Property")
    print("=" * 50)
    print(f"Balance qua property: {acc1.balance:,.0f} VNĐ")
    try:
        acc1.balance = -500_000        # setter chặn giá trị âm
    except ValueError as e:
        print(f"Lỗi setter: {e}")

    print("\n" + "=" * 50)
    print("PHẦN 5: classmethod & staticmethod")
    print("=" * 50)
    data = {"owner": "Pham Van D", "account_number": "MB004", "balance": 3_000_000}
    acc4 = BankAccount.from_dict(data)
    print(acc4)

    print(f"validate_amount(50000) : {BankAccount.validate_amount(50_000)}")   # True
    print(f"validate_amount(-100)  : {BankAccount.validate_amount(-100)}")     # False
    print(f"validate_amount('abc') : {BankAccount.validate_amount('abc')}")    # False