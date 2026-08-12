from user import User
from account  import Account
from transaction import Transaction

class BankingApp:
    """Main controller for the Python Bank CLI application."""

    def __init__(self):
        self.current_user = None     # holds logged-in User object

    # ── Helpers ───────────────────────────────────────────
    def _banner(self):
        print("\n" + "="*50)
        print("      🏦  PYTHON BANK  — OOP + MySQL")
        print("="*50)

    def _divider(self):
        print("-"*50)

    def _get_float(self, prompt):
        try:
            return float(input(prompt))
        except ValueError:
            print("❌ Invalid number.")
            return 0

    # ── Auth screens ──────────────────────────────────────
    def register_screen(self):
        self._divider()
        print("  REGISTER NEW USER")
        self._divider()
        username  = input("Username   : ")
        fname = input("First Name      :")
        surname = input('surname   :')
        email     = input("Email      : ")
        password  = input("Password   : ")
        User.register(username,fname,surname,email,password)

    def login_screen(self):
        self._divider()
        print("  LOGIN")
        self._divider()
        username = input("Username : ")
        password = input("Password : ")
        self.current_user = User.login(username, password)

    # ── Service menu ──────────────────────────────────────
    def service_menu(self):
        while True:
            print(f"\n  Hello, {self.current_user.fname}!")
            self._divider()
            print("  1. Deposit")
            print("  2. Withdraw")
            print("  3. Open Account")
            print("  4. Close Account")
            print("  5. View My Accounts")
            print("  6. Transaction History")
            print("  7. Delete a Transaction")
            print("  8. Logout")
            self._divider()
            choice = input("  Select: ")

            if   choice == "1": self.do_deposit()
            elif choice == "2": self.do_withdraw()
            elif choice == "3": self.do_open_account()
            elif choice == "4": self.do_close_account()
            elif choice == "5": self.do_view_accounts()
            elif choice == "6": self.do_history()
            elif choice == "7": self.do_delete_transaction()
            elif choice == "8":
                print("👋 Logged out. Goodbye!")
                self.current_user = None
                break
            else:
                print("❌ Invalid option.")

    # ── Service handlers ──────────────────────────────────
    def do_deposit(self):
        acc    = input("Account number: ")
        amount = self._get_float("Amount (KES): ")
        Transaction.deposit(acc, self.current_user.user_id, amount)

    def do_withdraw(self):
        acc    = input("Account number: ")
        amount = self._get_float("Amount (KES): ")
        Transaction.withdraw(acc, self.current_user.user_id, amount)

    def do_open_account(self):
        print("Types: savings / current")
        acc_type = input("Account type: ").lower().strip()
        if acc_type not in ["savings", "current"]:
            print("❌ Invalid type.")
            return
        Account.open_acc(self.current_user.user_id, acc_type)

    def do_close_account(self):
        acc = input("Account number to close: ")
        confirm = input(f"Close {acc}? (yes/no): ")
        if confirm.lower() == "yes":
            Account.close_acc(acc, self.current_user.user_id)

    def do_view_accounts(self):
        accounts = Account.get_user(self.current_user.user_id)
        if not accounts:
            print("No active accounts. Open one first (option 3).")
        else:
            for a in accounts: print(" ", a)

    def do_history(self):
        acc = input("Account number: ")
        Transaction.get_history(acc, self.current_user.user_id)

    def do_delete_transaction(self):
        txn_id = input("Transaction ID to delete: ")
        if txn_id.isdigit():
            Transaction.delete_transaction(int(txn_id), self.current_user.user_id)
        else:
            print("❌ Invalid ID.")

    # ── Main application loop ─────────────────────────────
    def run(self):
        self._banner()
        while True:
            print("\n  1. Register")
            print("  2. Login")
            print("  3. Exit")
            self._divider()
            choice = input("  Select: ")
            if   choice == "1": self.register_screen()
            elif choice == "2":
                self.login_screen()
                if self.current_user:
                    self.service_menu()
            elif choice == "3":
                print("👋 Thank you for using Python Bank!")
                break
            else:
                print("❌ Invalid choice.")

# ── Run the application ───────────────────────────────
if __name__ == "__main__":
    app = BankingApp()
    app.run()