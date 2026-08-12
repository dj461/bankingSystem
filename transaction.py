from databaseConnection import DbConnect

class Transaction():
    '''handles all our transactions (deposits, withdrawals, transaction history)'''
    def __init__(self, acc_id, txn_id, txn_type, amount, balance_after, txn_date):
        self.acc_id = acc_id
        self.txn_id = txn_id
        self.txn_type = txn_type
        self.ampunt = amount
        self.balance_after = balance_after
        self.txn_date = txn_date


        def __str__(self):
            sign = '+' if self.txn_type == 'deposit' else '-'
            return (f'[[#(self.txn_id)] {str(self.self.txn_date)[:19]} |'
                    f'{self.txn_type.capitalize():<12} {sign} KES{self.amount:>12, 2f}' |
                    f'Bal: KES {self.balance_after: ,2f}')

@classmethod
def deposit(cls, account_number, user_id, amount):
        if amount <= 0:
            print("❌ Amount must be positive.")
            return
        cursor = DbConnect.get_cursor()
        conn   = DbConnect.get_connection()
        # 1. Fetch the account
        cursor.execute(
            "SELECT accid,balance FROM account WHERE acc_num=%s AND userid=%s AND is_active=TRUE",
            (account_number, user_id)
        )
        row = cursor.fetchone()
        if not row:
            print("❌ Account not found.")
            return
        new_balance = float(row['balance']) + amount
        # 2. Update balance
        cursor.execute("UPDATE account SET balance=%s WHERE accid=%s", (new_balance, row['accid']))
        # 3. Record transaction
        cursor.execute(
            "INSERT INTO transaction (accid,txn_type,amount,balance_after) VALUES (%s,%s,%s,%s)",
            (row['id'], 'deposit', amount, new_balance)
        )
        conn.commit()
        print(f"✅ Deposited KES {amount:,.2f}. New balance: KES {new_balance:,.2f}")

    # ── Withdraw ─────────────────────────────────────────
@classmethod
def withdraw(cls, account_number, user_id, amount):
        if amount <= 0:
            print("❌ Amount must be positive.")
            return
        cursor = DbConnect.get_cursor()
        conn   = DbConnect.get_connection()
        cursor.execute(
            "SELECT accid,balance FROM account WHERE acc_num=%s AND userid=%s AND is_active=1",
            (account_number, user_id)
        )
        row = cursor.fetchone()
        if not row:
            print("❌ Account not found.")
            return
        if amount > float(row['balance']):
            print(f"❌ Insufficient funds. Balance: KES {row['balance']:,.2f}")
            return
        new_balance = float(row['balance']) - amount
        cursor.execute("UPDATE account SET balance=%s WHERE id=%s", (new_balance, row['id']))
        cursor.execute(
            "INSERT INTO transaction (account_id,txn_type,amount,balance_after) VALUES (%s,%s,%s,%s)",
            (row['id'], 'withdrawal', amount, new_balance)
        )
        conn.commit()
        print(f"✅ Withdrew KES {amount:,.2f}. New balance: KES {new_balance:,.2f}")